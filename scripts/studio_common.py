"""immersive.py、comic.py、website.py 共用的部分：連線、送出、查進度、下載。

補足 notebooklm-py 0.8.7 還沒有的素材格式；官方支援後即可刪除。
請求格式參考 gemini-notebook-mcp-cli（MIT）的原始碼，屬於非公開介面，可能隨時失效。
"""

import argparse
import asyncio
import contextlib
import json
import sys
import tempfile
from datetime import datetime
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent.parent / "output"
MAX_PROMPT = 5000
COMPLETED, FAILED = 3, 4


class UsageError(Exception):
    """參數、檔案或素材狀態有問題。"""


def check_prompt(text):
    text = text.strip()
    if not text:
        raise UsageError("提示詞是空的。")
    if len(text) > MAX_PROMPT:
        raise UsageError(f"提示詞有 {len(text)} 字，上限是 {MAX_PROMPT} 字。")
    return text


def request(notebook_id, source_ids, type_code, slot, options):
    """組出建立素材的請求：類型在第 2 格、來源在第 3 格、設定在 slot。純運算，不連線。"""
    if not source_ids:
        raise UsageError("筆記本沒有可用的來源。")
    content = [None] * (slot + 1)
    content[2] = type_code
    content[3] = [[[s]] for s in source_ids]
    content[slot] = options
    return [[2], notebook_id, content]


def open_client():
    from notebooklm import NotebookLMClient

    # 套件把「建立素材」設為不自動重試，不會因此重複扣額度。
    return NotebookLMClient.from_storage()


def current_notebook():
    from notebooklm.cli.helpers import get_current_notebook

    return get_current_notebook()


def need_notebook(args):
    notebook = args.notebook or current_notebook()
    if not notebook:
        raise UsageError("請用 -n 指定筆記本 ID（uv run notebooklm list 可以查）。")
    return notebook


async def create(args, kind, build, settings, download):
    """build(notebook, sources, prompt) 回傳請求內容；沒有 --confirm 就只離線預覽。

    送出後預設會等到完成，再用 download(args) 下載。
    """
    try:
        prompt = Path(args.prompt_file).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        raise UsageError(f"讀不到提示詞檔：{exc}") from exc

    if not args.confirm:
        notebook = args.notebook or current_notebook() or "<筆記本ID>"
        params = build(notebook, args.source or ["<送出時帶入全部來源>"], prompt)
        print(json.dumps(params, ensure_ascii=False, indent=2))
        print("\n以上只是離線預覽，沒有送出。確定要用額度生成時，再加 --confirm。")
        return 0

    notebook = need_notebook(args)
    build(notebook, args.source or ["x"], prompt)  # 連線前先檢查參數
    if args.out and Path(args.out).exists():
        raise UsageError(f"{args.out} 已經存在，不覆蓋。請換個檔名。")
    async with open_client() as client:
        title = (await client.notebooks.get(notebook)).title
        sources = args.source or await client.notebooks.get_source_ids(notebook)
        params = build(notebook, sources, prompt)
        print(f"送到筆記本「{title}」（{notebook}），{len(sources)} 個來源", flush=True)
        # 沿用套件的送出流程：不重試，並回報無法確認的結果。
        status = await client.artifacts._generation._call_generate(
            notebook, params, null_result_artifact_type=kind
        )
    args.artifact, args.notebook = status.task_id, notebook
    print(f"已送出，素材 ID：{status.task_id}（狀態：{status.status}）", flush=True)

    OUTPUT.mkdir(exist_ok=True)
    record = OUTPUT / f"{kind}_{status.task_id[:8]}.json"
    with record.open("x", encoding="utf-8") as f:
        json.dump(
            {
                "artifact_id": status.task_id,
                "notebook_id": notebook,
                "notebook_title": title,
                "source_ids": list(sources),
                "submitted_at": datetime.now().astimezone().isoformat(timespec="seconds"),
                "language": args.language,
                "prompt": prompt.strip(),
                **settings,
            },
            f, ensure_ascii=False, indent=2,
        )
    print(f"製作紀錄：{record}", flush=True)
    if args.no_download:
        return 0
    print("等待完成後自動下載，通常要幾分鐘到十幾分鐘……", flush=True)
    args.wait = True
    return await wait_status(args) or await download(args)


async def wait_status(args):
    notebook = need_notebook(args)
    async with open_client() as client:
        if args.wait:
            result = await client.artifacts.wait_for_completion(
                notebook, args.artifact, initial_interval=15, max_interval=30, timeout=args.timeout
            )
        else:
            result = await client.artifacts.poll_status(notebook, args.artifact)
    print(f"狀態：{result.status}" + (f"（{result.error}）" if result.error else ""))
    return 1 if result.is_failed else 0


def new_target(args, kind, suffix):
    target = Path(args.out) if args.out else OUTPUT / f"{kind}_{args.artifact[:8]}{suffix}"
    if target.exists():
        raise UsageError(f"{target} 已經存在，不覆蓋。請用 --out 換個檔名。")
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def pick_url(rows, artifact_id, type_code, slot):
    """從素材清單找出下載網址（漫畫和網站都放在設定欄的第 3 格）。"""
    row = next((r for r in rows if isinstance(r, list) and r and r[0] == artifact_id), None)
    if row is None:
        raise UsageError("這本筆記本裡找不到這個素材 ID。")
    if len(row) <= 4 or row[2] != type_code:
        raise UsageError("這個素材 ID 不是這支程式處理的類型。")
    if row[4] == FAILED:
        raise UsageError("這個素材生成失敗，無法下載。")
    if row[4] != COMPLETED:
        raise UsageError("這個素材還沒完成，請稍後再試。")
    try:
        url = row[slot][3]
    except (IndexError, TypeError):
        url = None
    if not isinstance(url, str) or not url.startswith("https://"):
        raise UsageError("找不到下載網址，Google 可能改了格式。")
    return url


@contextlib.contextmanager
def allow_html_attachment():
    """套件一律拒收 HTML（怕存到登入頁）；網站本身就是 HTML，改成只收「附件」。"""
    from notebooklm._artifact import downloads

    original = downloads._reject_html_download

    def only_attachment(response):
        disposition = response.headers.get("content-disposition", "").lower()
        if not disposition.startswith("attachment"):
            original(response)

    downloads._reject_html_download = only_attachment
    try:
        yield
    finally:
        downloads._reject_html_download = original


async def download_file(args, kind, suffix, type_code, slot, looks_right, guard):
    """下載到暫存資料夾，確認內容正確才放到目的地。"""
    notebook = need_notebook(args)
    target = new_target(args, kind, suffix)
    with tempfile.TemporaryDirectory(dir=target.parent, prefix=".download-") as tmp:
        staged = Path(tmp) / f"file{suffix}"
        async with open_client() as client:
            rows = await client.artifacts._downloads._list_raw(notebook)
            url = pick_url(rows, args.artifact, type_code, slot)
            with guard():
                await client.artifacts._downloads.download_url(url, str(staged))
        with staged.open("rb") as f:
            if not looks_right(f.read(1024)):
                raise UsageError(f"下載到的內容不是 {suffix} 檔，沒有存檔。")
        if target.exists():
            raise UsageError(f"{target} 已經存在，不覆蓋。")
        staged.rename(target)
    print(f"已下載：{target}（{target.stat().st_size / 1e6:.1f} MB）")
    return 0


def make_parser(description, run_create, run_download, *, language):
    """建立三支程式共用的子指令，回傳 (主解析器, 子指令集合, create 解析器)。"""
    parser = argparse.ArgumentParser(description=description)
    sub = parser.add_subparsers(dest="command", required=True)

    make = sub.add_parser("create", help="預覽請求；加 --confirm 才送出")
    make.add_argument("--prompt-file", required=True)
    make.add_argument("--language", default=language)
    make.add_argument("-s", "--source", action="append", help="只用指定來源 ID，可重複")
    make.add_argument("-n", "--notebook", help="筆記本完整 ID，預設用目前的筆記本")
    make.add_argument("--confirm", action="store_true", help="真的送出，會用到額度")
    make.add_argument("--no-download", action="store_true", help="送出後就結束，不等待、不下載")
    make.add_argument("--timeout", type=float, default=2400, help="最多等幾秒，預設 2400")
    make.add_argument("--out", help="下載的檔名，預設放在 output/")
    make.set_defaults(run=run_create)

    p = sub.add_parser("status", help="查進度")
    p.add_argument("artifact")
    p.add_argument("-n", "--notebook")
    p.add_argument("--wait", action="store_true")
    p.add_argument("--timeout", type=float, default=1800)
    p.set_defaults(run=wait_status)

    p = sub.add_parser("download", help="下載到 output/，不覆蓋舊檔")
    p.add_argument("artifact")
    p.add_argument("-n", "--notebook")
    p.add_argument("--out")
    p.set_defaults(run=run_download)
    return parser, sub, make


def run(parser, argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parser.parse_args(argv)
    try:
        return asyncio.run(args.run(args))
    except UsageError as exc:
        print(f"錯誤：{exc}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"失敗：{type(exc).__name__}: {exc}", file=sys.stderr)
        if getattr(args, "confirm", False) and getattr(args, "artifact", None):
            print(f"素材已經送出，不要重送。稍後用 status 和 download 接續，素材 ID：{args.artifact}",
                  file=sys.stderr)
        elif getattr(args, "confirm", False):
            print("請先到 NotebookLM 網頁確認有沒有開始生成，不要直接重送，以免重複扣額度。",
                  file=sys.stderr)
        return 1
