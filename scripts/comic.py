"""用現有的 notebooklm-py 登入狀態製作「漫畫」，下載成 PDF。

create 預設只離線預覽，加 --confirm 才會送出並用到額度：
  uv run python scripts/comic.py create --prompt-file prompts/comic.txt
  uv run python scripts/comic.py create --prompt-file prompts/comic.txt --confirm   （完成後自動下載）

等待中斷時，用素材 ID 接續：
  uv run python scripts/comic.py status 素材ID --wait
  uv run python scripts/comic.py download 素材ID
"""

import contextlib
import sys

import studio_common as common

COMIC_TYPE = 12
SLOT = 38
STYLES = {"default": 6, "watercolor": 1, "kawaii": 2, "fantasy": 3}
LENGTHS = {"one-page": 1, "medium": 2, "long": 3}


def build_params(notebook_id, source_ids, prompt, *, style="default", length="medium",
                 portrait=False, language="zh-Hant"):
    options = [
        common.check_prompt(prompt),
        language,
        STYLES[style],
        None, None, None,  # 用途不明，網頁版也是空的
        portrait,
        LENGTHS[length],
        None,  # 伺服器自己填
    ]
    return common.request(notebook_id, source_ids, COMIC_TYPE, SLOT, [options, ""])


async def cmd_create(args):
    settings = {"style": args.style, "length": args.length, "portrait": args.portrait}
    return await common.create(
        args, "comic",
        lambda nb, src, prompt: build_params(nb, src, prompt, language=args.language, **settings),
        settings, cmd_download,
    )


async def cmd_download(args):
    return await common.download_file(
        args, "comic", ".pdf", COMIC_TYPE, SLOT,
        lambda head: head.startswith(b"%PDF"), contextlib.nullcontext,
    )


def main(argv=None):
    parser, _, make = common.make_parser(
        "製作漫畫（非官方介面）", cmd_create, cmd_download, language="zh-Hant")
    make.add_argument("--style", choices=STYLES, default="default",
                      help="預設／水彩／可愛／奇幻")
    make.add_argument("--length", choices=LENGTHS, default="medium", help="單頁／中等／長篇")
    make.add_argument("--portrait", action="store_true", help="直式，預設是橫式")
    return common.run(parser, argv)


if __name__ == "__main__":
    sys.exit(main())
