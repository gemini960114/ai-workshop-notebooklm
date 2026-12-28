"""用現有的 notebooklm-py 登入狀態製作「沉浸式」語音摘要。

create 預設只離線預覽，加 --confirm 才會送出並用到額度：
  uv run python scripts/immersive.py create --prompt-file prompts/immersive.txt
  uv run python scripts/immersive.py catalog
  uv run python scripts/immersive.py create --prompt-file prompts/immersive.txt --confirm   （完成後自動下載）

等待中斷時，用素材 ID 接續：
  uv run python scripts/immersive.py status 素材ID --wait
  uv run python scripts/immersive.py download 素材ID
"""

import argparse
import sys

import studio_common as common

AUDIO_TYPE = 1
SLOT = 6
IMMERSIVE = 6
MINUTES = (5, 10, 20, 30, 40)
MAX_VOICES = 10


def build_params(notebook_id, source_ids, prompt, *, minutes=5, language="zh_Hant",
                 show="", voices=(), sound=""):
    if minutes not in MINUTES:
        raise common.UsageError(f"分鐘數只能是 {MINUTES}。")
    if len(voices) > MAX_VOICES:
        raise common.UsageError(f"聲音最多 {MAX_VOICES} 個。")
    options = [
        common.check_prompt(prompt),
        None,  # 傳統的短／預設／長，沉浸式不使用
        None,
        [[s] for s in source_ids],
        language,
        None,
        IMMERSIVE,
        None,  # 建議節目的類型代碼，自訂節目不填
        minutes,
    ]
    extra = [show.strip() or None, [list(v) for v in voices] or None, sound.strip() or None]
    while extra and extra[-1] is None:
        extra.pop()
    return common.request(notebook_id, source_ids, AUDIO_TYPE, SLOT, [None, options + extra])


def parse_voice(text):
    name, sep, description = text.partition("=")
    if not sep or not name.strip() or not description.strip():
        raise argparse.ArgumentTypeError("聲音要寫成「名稱=描述」。")
    return name.strip(), description.strip()


def read_audio_catalog(result):
    """取出格式目錄裡的語音格式：[(代碼, 名稱, 分鐘數)]。"""
    try:
        rows = result[0][0]
        # 有些回應會多包一層
        if rows and isinstance(rows[0], list) and rows[0] and isinstance(rows[0][0], list):
            rows = rows[0]
        found = [
            (r[0], r[1], r[3] if len(r) > 3 and isinstance(r[3], list) else [])
            for r in rows
            if isinstance(r, list) and len(r) > 1 and isinstance(r[0], int)
        ]
    except (TypeError, IndexError, KeyError):
        found = []
    if not found:
        raise common.UsageError("看不懂格式目錄的回應，Google 可能改了格式。")
    return found


async def cmd_catalog(args):
    from notebooklm.rpc import RPCMethod

    params = [[2, None, None, [1] + [None] * 9 + [[1]], [[1, 25, 4, 8, 10, 14, 2, 3, 6]]], None, 1]
    async with common.open_client() as client:
        result = await client.raw.call(RPCMethod.GET_CUSTOMIZATION_CHOICES, params)
    formats = read_audio_catalog(result)
    for code, title, minutes in formats:
        print(f"{code}  {title}  {minutes or ''}")
    if any(code == IMMERSIVE for code, *_ in formats):
        print("沉浸式：可見（伺服器有列出，能否成功生成仍要實測）")
        return 0
    print("沉浸式：目錄沒有列出")
    return 1


async def cmd_create(args):
    settings = {"minutes": args.minutes, "show": args.show, "voices": args.voice,
                "sound": args.sound}
    return await common.create(
        args, "immersive",
        lambda nb, src, prompt: build_params(nb, src, prompt, language=args.language, **settings),
        settings, cmd_download,
    )


async def cmd_download(args):
    notebook = common.need_notebook(args)
    target = common.new_target(args, "immersive", ".m4a")
    async with common.open_client() as client:
        saved = await client.artifacts.download_audio(notebook, str(target), args.artifact)
    print(f"已下載：{saved}")
    return 0


def main(argv=None):
    parser, sub, make = common.make_parser(
        "製作沉浸式語音摘要（非官方介面）", cmd_create, cmd_download, language="zh_Hant")
    sub.add_parser("catalog", help="查詢帳號看得到的語音格式（唯讀、會連線）").set_defaults(
        run=cmd_catalog)
    make.add_argument("--minutes", type=int, choices=MINUTES, default=5)
    make.add_argument("--show", default="", help="節目描述（選填）")
    make.add_argument("--voice", type=parse_voice, action="append", default=[],
                      metavar="名稱=描述", help="聲音描述，可重複（選填）")
    make.add_argument("--sound", default="", help="音樂與音效描述（選填）")
    return common.run(parser, argv)


if __name__ == "__main__":
    sys.exit(main())
