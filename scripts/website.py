"""用現有的 notebooklm-py 登入狀態製作「網站」，下載成單一 HTML。

create 預設只離線預覽，加 --confirm 才會送出並用到額度：
  uv run python scripts/website.py create --prompt-file prompts/website.txt
  uv run python scripts/website.py create --prompt-file prompts/website.txt --confirm   （完成後自動下載）

等待中斷時，用素材 ID 接續：
  uv run python scripts/website.py status 素材ID --wait
  uv run python scripts/website.py download 素材ID
"""

import sys

import studio_common as common

SITE_TYPE = 10
SLOT = 24
WEB_CRAFT = 1


def build_params(notebook_id, source_ids, prompt, *, language="zh-Hant"):
    options = [WEB_CRAFT, common.check_prompt(prompt), language, True]
    return common.request(
        notebook_id, source_ids, SITE_TYPE, SLOT, [None, None, None, None, None, options])


def looks_like_html(head):
    return head.lstrip(b"\xef\xbb\xbf \t\r\n").lower().startswith((b"<!doctype html", b"<html"))


async def cmd_create(args):
    return await common.create(
        args, "website",
        lambda nb, src, prompt: build_params(nb, src, prompt, language=args.language), {}, cmd_download,
    )


async def cmd_download(args):
    return await common.download_file(
        args, "website", ".html", SITE_TYPE, SLOT, looks_like_html, common.allow_html_attachment)


def main(argv=None):
    parser, *_ = common.make_parser(
        "製作網站（非官方介面）", cmd_create, cmd_download, language="zh-Hant")
    return common.run(parser, argv)


if __name__ == "__main__":
    sys.exit(main())
