這個專案用 `uv run notebooklm` 操作 NotebookLM，產出用繁體中文、台灣用語。

- 會用到額度的動作先問我。
- 不要刪除或覆蓋任何東西，也不要讀取登入憑證。
- 素材存到 `output/`，完成後對照來源檢查，有錯就告訴我；語音不用轉成文字，由我自己聽。
- 預設使用「天山棉花 203 天」這本筆記本；還沒有就先建立。
- 不熟指令時，先看 `uv run notebooklm --help`。
- 沉浸式語音、漫畫、網站用 `scripts/` 的 `immersive.py`、`comic.py`、`website.py`，先看 `--help`；加 `--confirm` 才會送出並用到額度，完成後自動下載。
