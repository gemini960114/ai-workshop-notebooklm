# NotebookLM 自然語言練習：天山棉花

用中文告訴 AI agent 想要什麼，由它操作 NotebookLM 製作報告、簡報和語音等素材。

教學網站：<https://gemini960114.github.io/ai-workshop-notebooklm/>

## 1. 安裝

先裝好工具、下載專案，再從自動或手動安裝選一種。

### 安裝 Git 和 uv

已經有的可以跳過。裝完要**關掉終端機再重開**。

Windows（PowerShell）：

```powershell
winget install Git.Git
winget install astral-sh.uv
```

macOS（需先安裝 [Homebrew](https://brew.sh)）：

```bash
brew install git uv
```

Linux（Debian/Ubuntu）：

```bash
sudo apt update
sudo apt install -y git curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

確認安裝成功，兩行都要顯示版本號碼：

```bash
git --version
uv --version
```

### 下載專案

先切換到想放專案的資料夾，再執行：

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/gemini960114/ai-workshop-notebooklm.git notebooklm-practice
cd notebooklm-practice
git sparse-checkout set scripts
```

- 只下載練習需要的檔案，不到 1 MB；範例影片和音檔請直接在[教學網站](https://gemini960114.github.io/ai-workshop-notebooklm/examples)看。
- 已經有 `notebooklm-practice` 資料夾時，把前兩行的名稱換成別的，例如 `notebooklm-practice2`。
- 要連教學網站和範例檔一起下載（約 100 MB），改用 `git clone https://github.com/gemini960114/ai-workshop-notebooklm.git`。
- 不想安裝 Git 的話，在 GitHub 頁面按 **Code → Download ZIP**，解壓縮後進入資料夾；這種方式會包含範例影片和音檔。

### 自動安裝（推薦）

在這個資料夾開啟 AI agent（例如 Claude Code），貼上：

```text
請在目前這個資料夾用 uv sync --locked 裝好環境，再安裝 Playwright 的 Chromium。
專案已經有 pyproject.toml 和 uv.lock，不要重新執行 uv init 或 uv add。
缺少的工具也一起安裝，需要我登入 Google 時再叫我，並確認可以連線。
最後執行 uv run notebooklm skill install --scope project，安裝操作 NotebookLM 的 skill。
```

- AI agent 要先裝好，它才能幫你安裝其他東西。
- 安裝過程會詢問是否允許執行指令，看過內容再同意。
- 登入時會跳出瀏覽器，請**自己**輸入帳號密碼，不要把密碼告訴 AI。電腦已經登入過就會略過。

### 手動安裝

在這個資料夾執行，三種系統相同：

```bash
uv sync --locked
uv run playwright install chromium
uv run notebooklm login
uv run notebooklm auth check --test
uv run notebooklm skill install --scope project
```

電腦已經登入過、想從頭再練習一次時，下載專案後執行：

```bash
uv sync --locked
uv run notebooklm skill install --scope project
uv run notebooklm login
uv run notebooklm auth check --test
```

- 登入會過期。看到 `Cookies may be expired` 時，執行 `uv run notebooklm login` 重新登入，再檢查一次。
- `skill install` 那行會安裝 skill，讓 AI agent 知道怎麼操作 NotebookLM。
- 本專案需要 Python 3.12 以上，電腦上沒有時，uv 通常會自動下載。
- `uv sync --locked` 會照 `uv.lock` 安裝，每個人拿到的套件版本都相同。
- Debian/Ubuntu 要在 `login` 之前多執行 `uv run playwright install-deps chromium`。
- 遇到問題請看[安裝與登入指南](NotebookLM_安裝與登入指南.md)。

## 2. 開始製作

安裝完成後，在這個資料夾**重新開啟 AI agent**，讓它讀到剛裝好的 skill，再貼上：

```text
先在本機檢查 source.txt 有沒有錯，把問題整理成 rules.txt 讓我確認。
確認後先建立 NotebookLM 筆記本「天山棉花 203 天」（已經有同名的就沿用），再上傳 source.txt，
最後生成一份給一般大眾看的重點報告，並遵守 rules.txt 的規則。
```

接下來的簡報、語音和可編輯 PowerPoint，請看 [自然語言範例](NotebookLM_自然語言製作素材範例_天山棉花.md)。

## 檔案說明

| 檔案 | 用途 |
| ----------------------------------------------------------------------------------------- | ------------------------------ |
| [NotebookLM_安裝與登入指南.md](NotebookLM_安裝與登入指南.md) | 完整安裝說明、換帳號與日常維護 |
| [NotebookLM_自然語言製作素材範例_天山棉花.md](NotebookLM_自然語言製作素材範例_天山棉花.md) | 每種素材的提示詞範例 |
| `source.txt` | 來源資料（種棉影片逐字稿的重點摘要，由作者以 AI 整理） |
| `CLAUDE.md`、`AGENTS.md` | AI agent 自動讀取的規則（兩份內容相同） |
| `scripts/` 的 `immersive.py`、`comic.py`、`website.py` | 製作沉浸式語音、漫畫和網站的小程式，由 AI agent 執行 |
| `docs/`、`package.json`、`scripts/` 的 `.mjs` 檔 | 教學網站，一般練習用不到（精簡下載不含 `docs/`） |
| `tests/` | 小程式的離線測試，一般練習用不到（精簡下載不含） |
| `output/` | 做好的素材（製作後才會出現） |
