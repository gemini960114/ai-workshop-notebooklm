# 用自然語言操作 NotebookLM 製作素材：天山棉花範例

整理日期：2026-12-28（依 notebooklm-py 0.8.7）

你用中文告訴 AI agent（例如 Claude Code）想要什麼，它會代為執行 `notebooklm` 指令，讓 NotebookLM 產生素材並下載回來。你不需要背指令。

```text
你（自然語言）→ AI agent → notebooklm 指令 → NotebookLM → 素材下載到專案資料夾
```

安裝細節與 macOS、Linux 的差別，請看 [NotebookLM_安裝與登入指南.md](NotebookLM_安裝與登入指南.md)。

## 1. 準備專案（方式 C1，只做一次）

已照 [README](README.md) 下載專案並安裝好的人，跳過下面這段，從「安裝工具內建的 skill」開始。

```bash
mkdir project
cd project
uv init --bare
uv add "notebooklm-py[browser]"
uv run playwright install chromium
uv run notebooklm login
uv run notebooklm auth check --test
```

登入要由你本人在瀏覽器完成，不要把密碼或憑證檔交給 AI agent。

接著安裝工具內建的 skill，讓 AI agent 知道怎麼操作 NotebookLM：

```bash
uv run notebooklm skill install --scope project
```

最後把來源檔案放進 `project`。本範例使用 `DEEPMIND.summary.original.txt`（種棉影片的 AI 摘要），再從 `project` 啟動 AI agent。

## 2. 第一句話：交代規則

每次開新對話先貼這段，也可以存成 `project/CLAUDE.md` 或 `AGENTS.md`，就不用重貼：

```text
這個專案用 uv run notebooklm 操作 NotebookLM，產出用繁體中文、台灣用語。
會用到額度的動作先問我；不要刪除或覆蓋任何東西，也不要讀取登入憑證。
素材存到 output/，完成後對照來源檢查，有錯就告訴我。
```

## 3. 適合這份資料的素材

這份資料的特色是**有時間順序、有衝突、有明確數字**，建議依序製作：

| 順序 | 素材     | 為什麼適合                             | 建議       |
| ---- | -------- | -------------------------------------- | ---------- |
| 1    | 重點報告 | 先確認內容正確，後面的素材才不會一起錯 | 必做       |
| 2    | 簡報     | 203 天的流程適合逐頁說明               | 必做       |
| 3    | 語音摘要 | 深夜搶工、減產等情節適合用聽的         | 必做       |
| 4    | 資訊圖表 | 500、430、37.6 公斤的對比一眼就懂      | 推薦       |
| 5    | 心智圖   | 整理種棉流程與技術名詞                 | 選做       |
| 6    | 測驗     | 教學時確認學生是否理解                 | 教學時再做 |
| 7    | 影片     | 適合對外分享，但等候較久               | 最後再做   |

## 4. 逐步對話範例

以下灰底文字都可以直接貼給 AI agent。只要說**想要什麼**，做法讓 AI 自己發揮；不滿意再補充要求。

### 4.1 建立筆記本並上傳來源

```text
用 DEEPMIND.summary.original.txt 建立一本 NotebookLM 筆記本「天山棉花 203 天」。
```

### 4.2 先檢查來源

```text
先檢查這份來源，列出重要日期、數字，以及可疑或矛盾的地方。
```

AI 應該會找出以下問題。如果有漏掉的，直接告訴它補上：

| 問題                                           | 處理方式                              |
| ---------------------------------------------- | ------------------------------------- |
| 印度、美國與新疆的土地和成本比較，單位有誤     | 不引用                                |
| 畝產有「四百多斤」、「420 公斤」、「430 公斤」 | 採用過磅後的 430 公斤，單位一律用公斤 |

### 4.3 建立共用限制

```text
把剛才發現的問題整理成 rules.txt，之後做每個素材都要遵守。
```

### 4.4 重點報告

```text
做一份給一般大眾看的重點報告。
```

### 4.5 簡報

```text
做一份 10 頁的簡報，手繪繪本風，由原創角色「沙沙」帶路解說。
沙沙是戴草帽的短髮小女孩，每頁造型要一致。
```

解說角色請用自己設計的原創造型。知名動漫角色有版權，不要要求工具仿畫。

### 4.6 把簡報改成可編輯版本

NotebookLM 下載的 PPTX，每頁其實是一整張圖片，不能直接改字。把檔案交給 AI agent，用一段話說明即可，不需要另外安裝 skill：

```text
把 output/cotton.pptx 重做成文字和圖表都可以編輯的 PowerPoint，插圖和版面維持原樣。
另存新檔，完成後逐頁檢查畫面。
```

想要更多效果，再補一句：

| 需求     | 補充這句                                         |
| -------- | ------------------------------------------------ |
| 核對內容 | 「文字順便對照來源檔，有錯就修正並列出來。」     |
| 逐點播放 | 「每個重點設成點一下才出現，標題一開始就顯示。」 |
| 講稿     | 「每頁備註加上約 30 秒的講稿。」                 |
| 只改幾頁 | 「只處理第 2、6、8 頁，其他頁保持原樣。」        |

- 人物和背景仍是圖片，不能單獨移動；可以編輯的是文字和圖表。
- 這一步在自己的電腦上處理，不會用到 NotebookLM 額度。
- 完成後請自己用 PowerPoint 開啟，點幾處文字並播放一次。

### 4.7 語音摘要

以下提示文字不綁定主題，換成別的來源也能直接用。最簡單的說法：

```text
做一集語音摘要，讓完全不懂這個主題的人也聽得津津有味。
```

想指定風格，從以下四個範例選一個。每做一集都會用到額度，不必全做。

| 範例 | 格式              | 聽起來像               | 怎麼做                    |
| ---- | ----------------- | ---------------------- | ------------------------- |
| A    | 深入探索          | 雙人 podcast           | 貼給 AI agent             |
| B    | 沉浸式（BETA 版） | 一人旁白的聲音紀錄片   | 貼到 NotebookLM 網頁      |
| C    | 沉浸式（BETA 版） | 有音樂和音效的雙人對談 | 貼到 NotebookLM 網頁      |
| D    | 沉浸式（BETA 版） | 多角色廣播劇           | 貼到 NotebookLM 網頁      |

#### 範例 A：深入探索，雙人 podcast

```text
用「深入探索」格式做一集雙人 podcast，讓兩位主持人熱烈討論來源中的重點和故事。
讓完全不懂這個主題的人也聽得津津有味。
```

#### 沉浸式（BETA 版）怎麼做

沉浸式結合音樂與聲景，生動呈現來源內容。notebooklm-py 0.8.7 的指令還沒有這個格式，要自己在網頁上操作：

1. 在 NotebookLM 網頁開啟你的筆記本。
2. 在「工作室」選「語音摘要」，格式選「沉浸式」。
3. 語言選「中文（繁體）」，節目選「自訂」，貼上範例 B、C 或 D 的文字。
4. 選擇長度後生成，建議先用最短的試聽。

- 需年滿 18 歲。功能推出不久，看不到選項時請先做範例 A。
- 人數沒有專用欄位，要寫在提示文字裡。實際人數和中文發音不一定完全符合要求，做完請試聽。
- 網頁上的 NotebookLM 讀不到 `rules.txt`，來源的數字有矛盾時，要自己補一句，例如「產量以每畝 430 公斤為準」。

#### 範例 B：沉浸式，單人聲音紀錄片

```text
用繁體中文做一集聲音紀錄片，只要一位旁白，配上音樂和符合現場的聲音。
讓完全不懂這個主題的人也聽得津津有味。
```

#### 範例 C：沉浸式，雙人對談

```text
用繁體中文做一集雙人對談，只要兩位主持人，配上音樂和音效。
讓完全不懂這個主題的人也聽得津津有味。
```

#### 範例 D：沉浸式，多角色廣播劇

```text
用繁體中文把來源中最精彩的一段做成廣播劇，由不同角色演出，配上音樂和音效。
事件和數字要照來源。
```

廣播劇的對白是 AI 改編的，不是當事人原話。公開分享時請註明。

#### 加入自己的想法

先用上面的範例做一集，聽完再挑一兩項補一句，不必全部寫：

| 可以改什麼 | 例如                               |
| ---------- | ---------------------------------- |
| 講給誰聽   | 「講給國小學生聽。」               |
| 主持人個性 | 「一位愛開玩笑，一位很認真。」     |
| 故事重點   | 「多聊現場人物的經驗。」           |
| 音樂和氣氛 | 「前面緊張一點，結尾溫暖一點。」   |
| 開場方式   | 「從最緊張的一刻開始說。」         |

### 4.8 資訊圖表

```text
做一張直式資訊圖表，讓人一眼看懂整個過程和最後的成果。
```

### 4.9 心智圖與測驗

```text
做一份心智圖，再出一份附答案的測驗。
```

### 4.10 影片

```text
做一支水彩風格的說明影片，完成後通知我。
```

### 4.11 換成自己的主題

4.2 之後的提示文字大多可以直接沿用，只要改這幾處：

| 要改的地方             | 本範例                                                    |
| ---------------------- | --------------------------------------------------------- |
| 來源檔名（4.1、第 5 節） | `DEEPMIND.summary.original.txt`                         |
| 筆記本名稱（4.1）      | 「天山棉花 203 天」，`CLAUDE.md` 或 `AGENTS.md` 有寫也要改 |
| 簡報角色（4.5）        | 沙沙，可換成自己設計的角色                                |
| 交付前檢查（第 8 節）  | 換成自己來源裡的日期和數字                                |

如果資料夾裡已有上一個主題的 `rules.txt`，請換一個新資料夾再開始，以免 AI 套用舊規則。

## 5. 也可以一次交代完

熟悉流程後，一段話就能完成必做的三項：

```text
用 DEEPMIND.summary.original.txt 在 NotebookLM 做一套給一般大眾的素材：重點報告、簡報、語音摘要。
先檢查來源有沒有錯，列出計畫讓我確認，再開始做。
```

## 6. 不滿意時怎麼說

| 狀況           | 可以這樣說                                |
| -------------- | ----------------------------------------- |
| 角色前後不一致 | 「第 1 頁的服裝和其他頁不同，只改這頁。」 |
| 數字或說法錯誤 | 「第 6 頁說錯了，除草的是拖拉機。」       |
| 文字太多       | 「文字太多，精簡一半。」                  |
| 想自己改字     | 見 [4.6](#46-把簡報改成可編輯版本)         |
| 額度不足       | 「先停，剩下的明天再做。」                |

重做也會再用一次額度，能只改一頁就不要整份重做。

## 7. 背後執行的指令（供對照）

AI agent 大致會執行以下指令。`NB_ID` 是筆記本 ID，`TASK_ID` 是產生素材時回傳的 ID：

```bash
uv run notebooklm create "天山棉花 203 天" --json
uv run notebooklm source add DEEPMIND.summary.original.txt --type file -n NB_ID --json
uv run notebooklm source wait SOURCE_ID -n NB_ID
uv run notebooklm ask "列出重要日期、數字與單位" -n NB_ID

uv run notebooklm generate report --prompt-file prompts/report.txt --format custom --language zh_Hant -n NB_ID --json
uv run notebooklm generate slide-deck --prompt-file prompts/slides.txt --language zh_Hant -n NB_ID --json
uv run notebooklm generate audio --prompt-file prompts/audio.txt --format deep-dive --language zh_Hant -n NB_ID --json
uv run notebooklm generate infographic --prompt-file prompts/infographic.txt --orientation portrait --language zh_Hant -n NB_ID --json
uv run notebooklm generate video --prompt-file prompts/video.txt --style watercolor --language zh_Hant -n NB_ID --json

uv run notebooklm artifact wait TASK_ID -n NB_ID --timeout 1800
uv run notebooklm download slide-deck output/cotton.pdf -n NB_ID -a TASK_ID --no-clobber
uv run notebooklm download slide-deck output/cotton.pptx --format pptx -n NB_ID -a TASK_ID --no-clobber
```

## 8. 交付前檢查

- [ ] 播種 3 月 23 日、採收 10 月 12 日，共 203 天
- [ ] 目標 500 公斤、實際 430 公斤、七十多年前 37.6 公斤，單位都是公斤
- [ ] 17.5 個棉包、一千多個三通、吐絮率超過 95%
- [ ] 除草由拖拉機完成，無人機負責後續植保噴灑
- [ ] 沒有印度、美國的比較
- [ ] 公開分享前，確認來源影片的使用授權，並標示插圖或語音由 AI 產生
