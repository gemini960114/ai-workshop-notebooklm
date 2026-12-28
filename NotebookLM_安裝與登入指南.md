# notebooklm-py 安裝與登入指南

適用系統：Windows 10/11、macOS、Linux（Debian/Ubuntu、Fedora）
整理日期：2026-12-28（依 0.8.7 版文件）
專案網址：<https://github.com/teng-lin/notebooklm-py>

`notebooklm-py` 是**非官方**工具，可以用指令操作 NotebookLM。它不需要 API 金鑰：你在瀏覽器登入 Google 後，工具會把登入憑證（cookie）存在自己的電腦，之後的指令都靠這份憑證執行。

## 先選安裝方式

| 你的需求 | 選擇 |
|---|---|
| 只想在終端機下指令 | [方式 A：直接安裝](#方式-a直接安裝)（最簡單） |
| 修改 `notebooklm-py` 本身、跑測試、送 PR | [方式 B：git clone](#方式-bgit-clone) |
| 用它開發自己的專案（含使用 AI agent） | [方式 C：自己的專案](#方式-c自己的專案) |

三種方式都要先完成步驟 1。

## 步驟 1：安裝必要工具

需要 `uv`（Python 套件管理工具）；方式 B 和 C2 還需要 `git`。Python 需 3.10 以上，電腦上沒有時，uv 通常會自動下載。

### Windows（PowerShell）

```powershell
winget install astral-sh.uv
winget install Git.Git
```

### macOS（終端機）

需先安裝 [Homebrew](https://brew.sh)。

```bash
brew install uv git
```

### Linux

Debian/Ubuntu：

```bash
sudo apt update
sudo apt install -y git curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Fedora：

```bash
sudo dnf install -y git curl
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 確認安裝成功（三種系統相同）

**關掉終端機再重開**，然後執行：

```bash
uv --version
git --version
```

## 方式 A：直接安裝

三種系統的指令相同：

```bash
uv tool install "notebooklm-py[browser]"
notebooklm --version
```

如果顯示找不到 `notebooklm`，執行 `uv tool update-shell`，再重開終端機。

接著跳到[步驟 2：登入](#步驟-2登入)。第一次登入會自動下載 Chromium 瀏覽器（約 170 MB，沒有進度條，請耐心等候）。

## 方式 B：git clone

適合要修改這個工具本身的人。環境 `.venv` 會建在 `notebooklm-py` 資料夾裡。

先切換到想放專案的資料夾。三種系統的指令相同：

```bash
git clone https://github.com/teng-lin/notebooklm-py.git
cd notebooklm-py
uv sync --frozen --extra browser
uv run playwright install chromium
```

**Debian/Ubuntu** 還要安裝瀏覽器需要的系統套件：

```bash
uv run playwright install-deps chromium
```

> **方式 B 的重要差別**：後面所有 `notebooklm` 指令前都要加 `uv run`，而且要在 `notebooklm-py` 資料夾裡執行。例如 `uv run notebooklm login`。

要修改程式並跑測試的人，把 `uv sync` 那行改成：

```bash
uv sync --frozen --extra browser --extra dev --extra markdown
```

## 方式 C：自己的專案

適合要用 `notebooklm-py` 寫自動化腳本、做簡報或語音的人。環境 `.venv` 建在**自己的專案資料夾**，不用進入 `notebooklm-py`。

C1 和 C2 選一種即可，三種系統的指令相同。

### C1：安裝發行版（推薦）

不需要原始碼時用這種：

```bash
mkdir project
cd project
uv init --bare
uv add "notebooklm-py[browser]"
uv run playwright install chromium
```

### C2：連到 clone 下來的原始碼

想邊看或邊改原始碼時用這種：

```bash
mkdir project
cd project
git clone https://github.com/teng-lin/notebooklm-py.git
uv init --bare
uv add --no-workspace --editable "./notebooklm-py[browser]"
uv run playwright install chromium
```

- `--editable`：直接使用 clone 的原始碼，修改後立即生效。
- `--no-workspace`：不要省略。少了它，uv 會把兩個資料夾併成同一個工作區，在 `notebooklm-py` 裡執行 `uv sync` 會動到外層的 `.venv`。

完成後的結構：

```text
project/
├─ .venv/            ← 你的環境（uv 自動建立）
├─ pyproject.toml    ← 你的套件清單
├─ uv.lock
├─ 你的程式.py
└─ notebooklm-py/    ← 只有 C2 才有
```

### 使用方式

- 都在 `project` 資料夾裡執行，不用手動啟用 `.venv`。
- 指令前加 `uv run`，例如 `uv run notebooklm login`。
- 執行自己的程式：`uv run python 你的程式.py`
- 加裝其他套件：`uv add 套件名稱`
- **Debian/Ubuntu** 還要執行一次 `uv run playwright install-deps chromium`。

### AI agent 要在哪一層啟動

| 要做的事 | 啟動位置 |
|---|---|
| 開發自己的專案 | `project` |
| 修改 `notebooklm-py` 本身 | `project/notebooklm-py`（讀得到該專案的 `CLAUDE.md` 和 `AGENTS.md`） |

使用 C2 時，建議在 `project` 放一份 `CLAUDE.md` 或 `AGENTS.md`，寫明「`notebooklm-py/` 只供參考，不要修改」。

## 步驟 2：登入

> 方式 B 和 C 的指令前都要加 `uv run`，以下不再重複。

```bash
notebooklm login
```

1. 畫面會開啟瀏覽器。
2. 自己輸入 Google 帳號密碼，並完成兩步驟驗證。
3. 偵測到登入後會自動存檔。預設時限是 5 分鐘。

瀏覽器有問題時，改用電腦上已安裝的瀏覽器：

| 狀況 | 指令 |
|---|---|
| 內建瀏覽器閃退（例如 macOS 15 以上） | `notebooklm login --browser chrome` |
| 單位規定用 Edge 登入 | `notebooklm login --browser msedge` |

**沒有桌面畫面的 Linux 主機**：無法直接開瀏覽器登入。請先在有畫面的電腦登入，再依[官方安裝文件](https://github.com/teng-lin/notebooklm-py/blob/main/docs/installation.md)的 Headless server 段落設定。

## 步驟 3：確認成功

```bash
notebooklm auth check --test
notebooklm list
```

第一行會實際連線測試，第二行應列出你的筆記本。`notebooklm status` 只顯示目前選取的筆記本，不能用來判斷是否已登入。

## 日常維護

| 需求 | 指令 |
|---|---|
| 更新登入憑證 | `notebooklm auth refresh` |
| 出現 Unauthorized 或跳回登入頁 | `notebooklm login` |
| 換另一個 Google 帳號 | `notebooklm login --fresh` |
| 登出並清除憑證 | `notebooklm auth logout` |
| 更新工具（方式 A） | `uv tool upgrade notebooklm-py` |
| 更新工具（方式 B） | `git pull`，再執行 `uv sync --frozen --extra browser` |
| 更新工具（方式 C1） | `uv lock --upgrade-package notebooklm-py`，再執行 `uv sync` |
| 更新工具（方式 C2） | `git -C notebooklm-py pull`，再執行 `uv sync` |

## 憑證位置與安全

| 系統 | 預設位置 |
|---|---|
| Windows | `C:\Users\你的帳號\.notebooklm\profiles\default\storage_state.json` |
| macOS | `/Users/你的帳號/.notebooklm/profiles/default/storage_state.json` |
| Linux | `/home/你的帳號/.notebooklm/profiles/default/storage_state.json` |

- **這個檔案等同帳號權限。** 不要傳給別人、上傳 GitHub，或貼到聊天室和 AI 對話裡。
- **每個人用自己的帳號登入**，不要共用憑證檔。
- **使用公司或學校帳號前**，先向管理員確認是否允許搭配非官方工具。
- **專案要放上 GitHub 時**，`.gitignore` 至少加入 `.venv/`、`.env`、`client_secret*.json`；使用 C2 時再加 `notebooklm-py/`。
- **共用電腦用完後**，執行 `notebooklm auth logout`。

## 參考資料

- [安裝說明](https://github.com/teng-lin/notebooklm-py/blob/main/docs/installation.md)
- [疑難排解](https://github.com/teng-lin/notebooklm-py/blob/main/docs/troubleshooting.md)
