# 用自然語言操作 NotebookLM 製作素材：天山棉花範例

整理日期：2026-12-28（依 notebooklm-py 0.8.7）

你用中文告訴 AI agent（例如 Claude Code）想要什麼，它會代為執行 `notebooklm` 指令，讓 NotebookLM 產生素材並下載回來。你不需要背指令。

```text
你（自然語言）→ AI agent → notebooklm 指令 → NotebookLM → 素材下載到專案資料夾
```

安裝細節與 macOS、Linux 的差別，請看 [NotebookLM_安裝與登入指南.md](NotebookLM_安裝與登入指南.md)。

## 1. 準備專案（只做一次）

**已照 [README](README.md) 完成安裝的人，請直接跳到 [4.1 檢查來源](#41-在自己的電腦檢查來源)。** 環境、skill、規則和來源檔 `source.txt`（種棉影片逐字稿的重點摘要，由作者以 AI 整理）都準備好了，在剛下載的專案資料夾開啟 AI agent 就能開始。想知道 AI 遵守哪些規則，請看 [`CLAUDE.md` 和 `AGENTS.md` 是什麼](#claudemd-和-agentsmd-是什麼)。

想從空資料夾建立自己的專案，請照[安裝與登入指南](NotebookLM_安裝與登入指南.md)的方式 C1 安裝並登入，再做這三件事：

1. 執行 `uv run notebooklm skill install --scope project`，安裝 skill。
2. 把自己的來源檔案放進專案資料夾。
3. 在專案資料夾開啟 AI agent，貼上第 2 節的規則。

## 2. 第一句話：交代規則

下載的專案已附上 `CLAUDE.md` 和 `AGENTS.md`，AI agent 會自動讀取，不用再貼。從空資料夾開始的人，每次開新對話先貼這段，或存成專案裡的 `CLAUDE.md` 或 `AGENTS.md`：

```text
這個專案用 uv run notebooklm 操作 Gemini Notebook（NotebookLM，兩個名稱指同一個服務），產出用繁體中文、台灣用語。
會用到額度的動作先問我；不要刪除或覆蓋任何東西，也不要讀取登入憑證。
素材存到 output/。有 rules.txt 就先讀並遵守。
素材一律由 NotebookLM 生成，不要自己製作；做不出來就告訴我。修改已下載的檔案除外。
```

### CLAUDE.md 和 AGENTS.md 是什麼

這是寫給 AI agent 看的工作規則，開新對話時會自動讀取，不必每次重講。

- **為什麼有兩份**：Claude Code 讀 `CLAUDE.md`，Codex 等其他工具讀 `AGENTS.md`。內容相同，改了一份，另一份也要跟著改。
- **寫了什麼**：用哪本筆記本、素材存在哪裡、用額度前要先問、素材一律由 NotebookLM 生成。
- **和 `rules.txt` 的差別**：這兩份管 AI **怎麼做事**，`rules.txt` 管素材的**內容要寫對**，例如產量以每畝 430 公斤為準。
- **怎麼改**：直接用中文編輯，或請 AI agent 幫你改。改完要重新開啟 AI agent 才會生效。

## 3. 適合這份資料的素材

這份資料的特色是**有時間順序、有衝突、有明確數字**，建議依序製作。素材名稱和 NotebookLM 網頁的「工作室」相同：

| 順序 | 素材     | 為什麼適合                             | 建議       | 怎麼做   |
| ---- | -------- | -------------------------------------- | ---------- | -------- |
| 1    | 報告     | 先確認內容正確，後面的素材才不會一起錯 | 必做       | AI agent |
| 2    | 簡報     | 203 天的流程適合逐頁說明               | 必做       | AI agent |
| 3    | 語音摘要 | 深夜搶工、減產等情節適合用聽的         | 必做       | AI agent |
| 4    | 資訊圖表 | 500、430、37.6 公斤的對比一眼就懂      | 推薦       | AI agent |
| 5    | 心智圖   | 整理種棉流程與技術名詞                 | 選做       | AI agent |
| 6    | 學習卡   | 先記住重要名詞和數字                   | 教學時再做 | AI agent |
| 7    | 測驗     | 教學時確認學生是否理解                 | 教學時再做 | AI agent |
| 8    | 影片摘要 | 適合對外分享，但等候較久               | 最後再做   | AI agent |
| 9    | 漫畫     | 有故事、有衝突，適合發揮創意           | 選做       | AI agent |
| 10   | 網站     | 把成果整理成一頁，方便分享             | 選做       | AI agent |

- **AI agent**：把提示文字貼給 AI agent，由它製作並下載。
- **沉浸式語音、漫畫和網站**：notebooklm-py 0.8.7 還沒有這三種格式，由專案附的小程式（`scripts/`）補上。AI agent 會自動使用，你照樣貼提示文字就好。
- **小程式失效時改用網頁**：小程式用的是非官方介面，Google 改版後可能不能用。從空資料夾開始的人也沒有這些小程式。這時請照各節的「改用網頁操作」。
- **自己在網頁製作時**：提示文字第一行「使用 Gemini Notebook……」是給 AI agent 看的，不用貼。
- **網頁讀不到 `rules.txt`**：自己在網頁製作時，把重要的規則補在提示文字後面，例如「產量以每畝 430 公斤為準」。
- **會用到額度的動作先確認**：包括生成、重做，以及向 NotebookLM 提問。請 AI agent 先問過你再做；自己在網頁操作時，也先看一下剩餘用量。
- **年齡限制**（依 2026-12-28 的 Google 說明）：
  - 需年滿 18 歲：[簡報](https://support.google.com/gemininotebook/answer/16757456?hl=zh-Hant)、[資訊圖表](https://support.google.com/gemininotebook/answer/16758265?hl=zh-Hant)、[網站](https://support.google.com/gemininotebook/answer/18945748?hl=zh-Hant)、沉浸式語音。
  - 部分功能需年滿 18 歲：[影片摘要](https://support.google.com/gemininotebook/answer/16454555?hl=zh-Hant)的視覺風格、[互動式報告](https://support.google.com/gemininotebook/answer/18323649?hl=zh-Hant)的部分內容。
  - 學員未滿 18 歲時，「必做」改為文件格式的報告和深入探索語音，再搭配心智圖、學習卡或測驗。
- 漫畫是新功能，不一定每個帳號都有。做不出來或在網頁看不到按鈕時，請先跳過。

## 4. 逐步對話範例

以下灰底文字都可以直接貼給 AI agent。只要說**想要什麼**，做法讓 AI 自己發揮；不滿意再補充要求。

### 4.1 在自己的電腦檢查來源

順序是先在自己的電腦檢查來源、整理規則，最後才建立筆記本並上傳來源。前兩步由 AI agent 直接讀檔案，不會用到 NotebookLM 額度。

```text
請直接讀取 source.txt 檢查內容，先不要建立筆記本，也不要向 NotebookLM 提問。
列出重要日期、數字，以及可疑或矛盾的地方。
```

AI 應該會找出以下問題。如果有漏掉的，直接告訴它補上：

| 問題                                           | 處理方式                              |
| ---------------------------------------------- | ------------------------------------- |
| 印度、美國與新疆的土地和成本比較，單位有誤     | 不引用                                |
| 畝產有「四百多斤」、「420 公斤」、「430 公斤」 | 採用過磅後的 430 公斤，單位一律用公斤 |
| 植保機器人雙臂寬「二十二元」                   | 應為「二十二公尺」                    |

### 4.2 整理成共用規則

```text
把剛才發現的問題和處理方式整理成 rules.txt，之後做每個素材都要遵守。
```

打開 `rules.txt` 看一遍，確認規則正確再繼續。

### 4.3 建立筆記本並上傳來源

```text
先建立一本 NotebookLM 筆記本，名稱是「天山棉花 203 天」；已經有同名的就沿用。
再把 source.txt 上傳到這本筆記本；已經上傳過就不要重複。
source.txt 保持原樣，不要修改；rules.txt 不用上傳，製作素材時把規則寫進提示詞。
```

### 4.4 報告

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本，生成一份給一般大眾看的重點報告。
內容要淺白好讀。
```

成品範例：[線上閱讀或下載報告](https://gemini960114.github.io/ai-workshop-notebooklm/examples#報告)

### 4.5 簡報

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
做一份 10 頁的簡報，手繪繪本風，由原創角色「沙沙」帶路解說。
沙沙是戴草帽的短髮小女孩，每頁造型要一致。
完成後下載 PPTX，存成 output/cotton.pptx。
```

解說角色請用自己設計的原創造型。知名動漫角色有版權，不要要求工具仿畫。

成品範例：[看 10 頁簡報](https://gemini960114.github.io/ai-workshop-notebooklm/examples#簡報)

### 4.6 把簡報改成可編輯版本

NotebookLM 下載的 PPTX，每頁其實是一整張圖片，不能直接改字。可以請 AI agent 重做成能編輯的版本，分兩步。

#### 先安裝 pptx skill（只做一次）

這是 Anthropic 公開的 skill，教 AI agent 怎麼製作和檢查 PowerPoint。把這段貼給 AI agent：

```text
請從 https://github.com/anthropics/skills 下載 skills/pptx 這個 skill，安裝到目前這個專案。
同時放到 .claude/skills/pptx 和 .agents/skills/pptx，已經有的話不要覆蓋。
只安裝這一個，完成後確認兩個資料夾裡都有 SKILL.md。
```

裝好後**重新開啟 AI agent**，它才讀得到新的 skill。

#### 重做成可編輯的簡報

```text
使用 pptx skill，把 output/cotton.pptx 重做成文字和圖表都可以編輯的 PowerPoint，插圖和版面維持原樣。
把圖上原本的文字清乾淨，不要留下殘影，也不要裁切插圖。
另存新檔，完成後把每頁轉成圖片，和原檔並排對照，有問題就修正。
缺少 Python 套件時用 uv run --with 臨時安裝，不要改動專案的 pyproject.toml 和 uv.lock；需要安裝其他軟體時先問我。
```

AI agent 大致會這樣做：

| 步驟              | 可用的工具                | 做什麼                                       |
| ----------------- | ------------------------- | -------------------------------------------- |
| 1. 取出原圖       | python-pptx               | 取出每頁的整張圖片                           |
| 2. 清掉圖上的字   | OpenCV                    | 連文字邊緣一起清掉，再用周圍的底色補平       |
| 3. 放上可編輯文字 | python-pptx、Pillow       | 照原本的位置、大小和顏色放回文字             |
| 4. 檢查畫面       | PowerPoint 或 LibreOffice | 轉成圖片，和原檔對照                         |

安裝 skill 不會順便裝好這些工具。Python 套件可以由 AI agent 用 `uv` 補上；第 4 步需要電腦已裝 PowerPoint 或 [LibreOffice](https://zh-tw.libreoffice.org/)（免費）。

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

成品範例：[下載可編輯版簡報](https://gemini960114.github.io/ai-workshop-notebooklm/showcase/cotton-editable.pptx)

### 4.7 語音摘要

以下提示文字不綁定主題，換成別的來源也能直接用。最簡單的說法：

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
做一集語音摘要，讓完全不懂這個主題的人也聽得津津有味。
```

沒指定格式時，會用預設的「深入探索」，做成雙人深談。

想指定風格，從以下五個範例選一個。每做一集都會用到額度，不必全做。

| 範例 | 格式              | 聽起來像               | 怎麼做                    |
| ---- | ----------------- | ---------------------- | ------------------------- |
| 摘要版 | 摘要            | 簡短的重點說明         | 貼給 AI agent             |
| A    | 深入探索          | 雙人 podcast           | 貼給 AI agent             |
| B    | 沉浸式（BETA 版） | 一人旁白的聲音紀錄片   | 貼給 AI agent             |
| C    | 沉浸式（BETA 版） | 有音樂和音效的雙人對談 | 貼給 AI agent             |
| D    | 沉浸式（BETA 版） | 多角色廣播劇           | 貼給 AI agent             |

#### 摘要版：快速掌握重點

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用「摘要」格式（--format brief）做一集簡短的語音摘要，讓人快速掌握來源的核心概念。
讓完全不懂這個主題的人也聽得懂。
```

「語音摘要」是這類素材的總稱，「摘要」才是格式名稱，所以要寫出「摘要」格式。

#### 範例 A：深入探索，雙人 podcast

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用「深入探索」格式做一集雙人 podcast，讓兩位主持人熱烈討論來源中的重點和故事。
讓完全不懂這個主題的人也聽得津津有味。
```

成品範例：[聽雙人 podcast](https://gemini960114.github.io/ai-workshop-notebooklm/examples#範例-a雙人-podcast)

#### 沉浸式（BETA 版）怎麼做

沉浸式結合音樂與聲景，生動呈現來源內容。把範例 B、C 或 D 貼給 AI agent，它會用 `scripts/immersive.py` 送出，完成後自動下載。

- B、C、D 選一個做就好，沉浸式用到的額度可能比一般語音多。
- 需年滿 18 歲。功能推出不久，做不出來時請先做範例 A。
- 長度有 5、10、20、30、40 分鐘，沒說就用 5 分鐘。實際長度會有出入，設 5 分鐘可能做出 3 分半。
- 人數、聲音和音樂都寫在提示文字裡。**想要配樂就要寫出來**，做完請試聽人聲清不清楚。

#### 沉浸式改用網頁操作

小程式不能用時，自己在網頁上做：

1. 在 NotebookLM 網頁開啟你的筆記本。
2. 在「工作室」選「語音摘要」，格式選「沉浸式」。
3. 語言選「中文（繁體）」，節目選「自訂」，貼上範例 B、C 或 D 的文字，再補上 `rules.txt` 的重要規則，例如「產量以每畝 430 公斤為準」。
4. 選擇長度後生成。

生成後把這段貼給 AI agent，由它下載：

```text
我在 NotebookLM 網頁做了一集沉浸式語音，請確認完成後下載到 output/，不要覆蓋舊檔。
```

#### 範例 B：沉浸式，單人聲音紀錄片

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用「沉浸式」格式、繁體中文做一集聲音紀錄片，只要一位旁白，配上音樂和符合現場的聲音。
讓完全不懂這個主題的人也聽得津津有味。
```

#### 範例 C：沉浸式，雙人對談

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用「沉浸式」格式、繁體中文做一集雙人對談，只要兩位主持人，配上音樂和音效。
讓完全不懂這個主題的人也聽得津津有味。
```

#### 範例 D：沉浸式，多角色廣播劇

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用「沉浸式」格式、繁體中文把來源中最精彩的一段做成廣播劇，由不同角色演出，配上音樂和音效。
```

廣播劇的對白是 AI 改編的，不是當事人原話。公開分享時請註明。

成品範例：[聽廣播劇](https://gemini960114.github.io/ai-workshop-notebooklm/examples#範例-d多角色廣播劇)

#### 範例 D 進階版：沉浸式，日系動漫風廣播劇

同樣是廣播劇，多寫一點自己的想法，例如聲線、情緒和音樂風格：

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
請從來源內容中挑選最精彩、最具戲劇張力的一段，用「沉浸式」格式、以繁體中文改編成廣播劇。
透過不同角色的聲線、情緒與生動對話呈現故事，搭配日系動漫風格的背景音樂（BGM）、情境音效及適當的旁白，營造鮮明的畫面感與戲劇氛圍。
劇情節奏應緊湊自然，富有情緒起伏與感染力，讓聽眾彷彿置身事件現場。
```

戲劇性越強，AI 越可能自己加情節。在意正確性時，最後補一句「事件和數字要照來源。」

成品範例：[聽日系動漫風廣播劇](https://gemini960114.github.io/ai-workshop-notebooklm/examples#範例-d-進階版日系動漫風廣播劇)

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
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
做一張直式資訊圖表，讓人一眼看懂整個過程和最後的成果。
```

成品範例：[看資訊圖表](https://gemini960114.github.io/ai-workshop-notebooklm/examples#資訊圖表)

### 4.9 心智圖、學習卡與測驗

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
做一份心智圖，整理來源的重點和彼此的關係。
```

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
做一組學習卡，挑出最重要的名詞和數字，用簡單的話解釋。
```

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
出一份附答案的測驗，確認大家有沒有看懂。
```

#### 轉成可以直接打開的網頁

這三種素材下載後多半是 JSON 檔，直接打開只會看到程式碼。把這段貼給 AI agent：

```text
把 output/ 裡的心智圖、學習卡和測驗 JSON，各轉成一個用瀏覽器就能打開的網頁。
學習卡可以翻面，測驗可以作答並顯示說明。內容不要改，另存新檔，完成後檢查畫面。
```

這一步在自己的電腦上處理，不會用到 NotebookLM 額度。

成品範例：[心智圖](https://gemini960114.github.io/ai-workshop-notebooklm/examples#心智圖)、[學習卡](https://gemini960114.github.io/ai-workshop-notebooklm/examples#學習卡)、[測驗](https://gemini960114.github.io/ai-workshop-notebooklm/examples#測驗)

### 4.10 影片摘要

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
做一支水彩風格的說明影片，完成後通知我。
```

未滿 18 歲不能選視覺風格，請拿掉「水彩風格的」。

成品範例：[看水彩風格影片](https://gemini960114.github.io/ai-workshop-notebooklm/examples#影片)

### 4.11 漫畫

請直接寫出要單頁還是多頁。沒寫時，AI agent 會自己決定，可能只做一頁。以下兩種選一個做，每做一份都會用到額度。

#### 單頁漫畫

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用繁體中文把來源中最精彩的一段畫成一頁漫畫，長度選「單頁」（--length one-page）。
讓完全不懂這個主題的人也看得懂。
```

#### 多頁漫畫

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用繁體中文把來源中最精彩的一段畫成多頁漫畫，長度選「中等」（--length medium），不要做成單頁。
讓完全不懂這個主題的人也看得懂。
```

想要更長，改成「長度選「長篇」（--length long）」。實際頁數由 NotebookLM 決定，不能指定剛好幾頁。

#### 調整與檢查

- 想調整時補一句就好，例如「水彩風」「直式」。風格有預設、水彩、可愛和奇幻。
- 漫畫的對白和畫面是 AI 改編的，做完請對照來源檢查。除了數字，也要看**圖裡的標示、時鐘和錯字**。角色請用原創造型。
- **改用網頁操作**：在「工作室」選「漫畫」，選好風格和長度，語言選「中文（繁體）」，貼上同一段文字和 `rules.txt` 的重要規則，再按「生成」。

成品範例：[看 12 頁漫畫](https://gemini960114.github.io/ai-workshop-notebooklm/examples#漫畫)

### 4.12 網站

```text
使用 Gemini Notebook（NotebookLM）的「天山棉花 203 天」筆記本製作。
用繁體中文做一個互動式介紹網站，讓第一次接觸這個主題的人快速看懂重點。
```

- 需年滿 18 歲，而且要有這本筆記本的編輯權限。
- 分享前先檢查文字、數字和**頁尾的資料來源名稱**，並確認來源的使用授權。
- **分享連結時要小心**：對方必須能存取**完整的筆記本**，等於連來源資料也一起分享。只想分享網站時，把下載到 `output/` 的檔案傳給對方就好。
- **改用網頁操作**：兩種做法選一種，完成後都在「工作室」開啟，或在「更多」選「下載」。
  - 在「對話」面板輸入「製作網站」，再貼上同一段文字和 `rules.txt` 的重要規則（Google 說明頁的做法）。
  - 在「工作室」選「網站」，語言選「中文（繁體）」，貼上同樣的內容，再按「生成」。
- 要公開分享連結或管理存取權限，必須使用個人帳戶，而且是筆記本的擁有者或編輯者。

詳細說明請看 [Google 的網站說明](https://support.google.com/gemininotebook/answer/18945748?hl=zh-Hant)。

#### 把網站改成網頁簡報

做好的網站是往下捲動的長網頁，不能翻頁。想用來上台報告，把這段貼給 AI agent：

```text
把 output/ 裡 NotebookLM 做好的網站，改成可以翻頁的網頁簡報。
內容不要改，只加上翻頁按鈕、鍵盤操作和全螢幕，另存新檔，完成後逐頁檢查畫面。
```

這一步在自己的電腦上處理，不會用到 NotebookLM 額度。

成品範例：[開啟網站和網頁簡報](https://gemini960114.github.io/ai-workshop-notebooklm/examples#網站與網頁簡報)

### 4.13 把成品整理成一個網頁

素材做多了，`output/` 會有很多檔案。最後把這段貼給 AI agent，做一個目錄網頁，點一下就能打開每份成品：

```text
把 output/ 裡的成品整理成一個目錄網頁，存成 output/index.html。
每份成品放一張卡片，寫上中文名稱和一句說明，點一下就能打開。圖片顯示縮圖，語音和影片可以直接播放，報告可以直接在頁面閱讀。
同一份素材有多個版本時只放最新的，JSON 紀錄檔和暫存檔不要放。
不要修改或搬動原本的檔案，完成後逐一檢查連結。
```

- 做好後，用瀏覽器打開 `output/index.html`。
- 網頁只是連到旁邊的檔案。要傳給別人時，請把**整個 `output/` 資料夾**壓縮後一起傳，只傳 `index.html` 會打不開成品。
- 簡報（PPTX）在瀏覽器裡通常會變成下載，下載後再用 PowerPoint 開啟。
- 之後又做了新素材，說「更新 output/index.html，加入新的成品」就好。
- 這一步在自己的電腦上處理，不會用到 NotebookLM 額度。

成品範例：[開啟成品目錄網頁](https://gemini960114.github.io/ai-workshop-notebooklm/showcase/index.html)

### 4.14 網頁上可以調整的設定

十種素材都能直接在網頁的「工作室」製作。語言選「中文（繁體）」，「來源」確認有勾選自己的檔案，再把提示文字貼到最下面的文字框（報告沒有文字框，改按範本上的鉛筆圖示）。其他設定先用預設值，想變化時再調整：

| 素材     | 可以調整什麼                                                       |
| -------- | ------------------------------------------------------------------ |
| 報告     | 格式：互動式或文件；範本：學習總覽或重點摘要                           |
| 簡報     | 格式：詳細簡報（自己閱讀）或簡報投影片（上台報告）；長度           |
| 語音摘要 | 格式：深入探索、摘要或沉浸式；長度（沉浸式為 5 到 40 分鐘）        |
| 影片摘要 | 格式：精簡（直式，Google 說明頁稱「簡短影片」）、說明影片（橫式）或電影級；視覺風格（只有說明影片能選） |
| 資訊圖表 | 方向、視覺風格（可愛、黏土、手繪筆記、動漫風等）、詳細程度         |
| 心智圖   | 只有語言和來源，重點寫在文字框                                     |
| 學習卡   | 卡片數量、難易度、是否包含圖片                                     |
| 測驗     | 問題數量、難易度、是否包含圖片、問題類型（選擇、填空、簡答）       |
| 漫畫     | 視覺風格、格式（方向）、長度                                       |
| 網站     | 只有語言和來源，想要的功能寫在文字框                               |

影片摘要的限制：

- **視覺風格**（例如水彩）限年滿 18 歲。
- **電影級**限年滿 18 歲，而且只支援英文，本教學用不到。

詳細說明請看 [Google 的影片摘要說明](https://support.google.com/gemininotebook/answer/16454555?hl=zh-Hant)。

做簡報時可以打開「檢查投影片大綱」，先看過並修改大綱再製作，減少重做。

網頁介面常更新，選項可能和這裡略有不同（依 2026-12-28 的畫面整理）。

### 4.15 換成自己的主題

第 4 節的提示文字大多可以直接沿用，只要改這幾處：

| 要改的地方             | 本範例                                                    |
| ---------------------- | --------------------------------------------------------- |
| 來源檔案（4.1、4.3、第 5 節） | `source.txt`，把自己的資料取成同樣檔名，提示文字就不用改 |
| 筆記本名稱（4.3 之後的每段提示文字） | 「天山棉花 203 天」，`CLAUDE.md` 或 `AGENTS.md` 有寫也要改 |
| 簡報角色（4.5）        | 沙沙，可換成自己設計的角色                                |
| 交付前檢查（第 8 節）  | 換成自己來源裡的日期和數字                                |

如果資料夾裡已有上一個主題的 `rules.txt`，請換一個新資料夾再開始，以免 AI 套用舊規則。

## 5. 也可以一次交代完

熟悉流程後，一段話就能完成必做的三項：

```text
先在本機檢查 source.txt 有沒有錯，把問題整理成 rules.txt，列出計畫讓我確認。
確認後先建立 NotebookLM 筆記本「天山棉花 203 天」（已經有同名的就沿用），再上傳 source.txt，
最後做一套給一般大眾的素材：重點報告、簡報、語音摘要。
```

## 6. 不滿意時怎麼說

| 狀況           | 可以這樣說                                |
| -------------- | ----------------------------------------- |
| 角色前後不一致 | 「第 1 頁的服裝和其他頁不同，只改這頁。」 |
| 數字或說法錯誤 | 「第 6 頁說錯了，除草的是拖拉機。」       |
| 文字太多       | 「文字太多，精簡一半。」                  |
| 想自己改字     | 見 [4.6](#46-把簡報改成可編輯版本)         |
| 額度不足       | 「先停，等額度重設再做。」                |

重做也會再用一次額度，能只改一頁就不要整份重做。額度每 5 小時重設一次，另有每週上限，詳見 [Google 的用量說明](https://support.google.com/gemininotebook/answer/17670842?hl=zh-Hant)。

## 7. 背後執行的指令（供對照）

檢查來源和整理 `rules.txt` 由 AI agent 直接讀寫檔案，不需要 `notebooklm` 指令。之後大致會執行以下指令。請依步驟判斷，不要整段複製執行。

**步驟 1：取得筆記本 ID（`NB_ID`）**

```bash
uv run notebooklm list --json
```

清單裡已有「天山棉花 203 天」，就用它的 ID。沒有才執行下面這行，並記下回傳的 ID：

```bash
uv run notebooklm create "天山棉花 203 天" --json
```

**步驟 2：取得來源 ID（`SOURCE_ID`）**

```bash
uv run notebooklm source list -n NB_ID --json
```

清單裡已有 `source.txt`，就用它的 ID。沒有才執行下面這行，並記下回傳的 ID：

```bash
uv run notebooklm source add source.txt --type file -n NB_ID --json
```

**步驟 3：等來源處理完成**

```bash
uv run notebooklm source wait SOURCE_ID -n NB_ID
```

想請 NotebookLM 再核對一次時，才執行下面這行。提問會用到額度，先確認再執行：

```bash
uv run notebooklm ask "列出重要日期、數字與單位" -n NB_ID
```

**步驟 4：產生素材**

`prompts/` 裡的檔案由 AI agent 製作時建立，下載的專案不會附上。想手動執行，請先建立 `prompts` 資料夾，把各節的提示詞存成 UTF-8 文字檔：

| 檔案              | 提示詞來源              |
| ----------------- | ----------------------- |
| `report.txt`      | 4.4 報告                |
| `slides.txt`      | 4.5 簡報                |
| `audio.txt`       | 4.7 語音摘要，範例 A    |
| `infographic.txt` | 4.8 資訊圖表            |
| `video.txt`       | 4.10 影片摘要           |
| `immersive.txt`   | 4.7 語音摘要，範例 B、C 或 D |
| `comic.txt`       | 4.11 漫畫               |
| `website.txt`     | 4.12 網站               |

手動執行時 NotebookLM 讀不到 `rules.txt`，重要規則要一起寫進提示詞檔。

每一行都會用到額度，只執行需要的那幾行，並記下回傳的 `TASK_ID`：

```bash
uv run notebooklm generate report --prompt-file prompts/report.txt --format custom --language zh_Hant -n NB_ID --json
uv run notebooklm generate slide-deck --prompt-file prompts/slides.txt --language zh_Hant -n NB_ID --json
uv run notebooklm generate audio --prompt-file prompts/audio.txt --format deep-dive --language zh_Hant -n NB_ID --json
uv run notebooklm generate infographic --prompt-file prompts/infographic.txt --orientation portrait --language zh_Hant -n NB_ID --json
uv run notebooklm generate flashcards "挑出最重要的名詞和數字" --language zh_Hant -n NB_ID --json
uv run notebooklm generate video --prompt-file prompts/video.txt --style watercolor --language zh_Hant -n NB_ID --json
```

影片的視覺風格限年滿 18 歲，未滿 18 歲請拿掉 `--style watercolor`。

**步驟 5：等待完成並下載**

```bash
uv run notebooklm artifact wait TASK_ID -n NB_ID --timeout 1800
uv run notebooklm download slide-deck output/cotton.pdf -n NB_ID -a TASK_ID --no-clobber
uv run notebooklm download slide-deck output/cotton.pptx --format pptx -n NB_ID -a TASK_ID --no-clobber
```

**沉浸式語音、漫畫和網站**

這三種用專案附的小程式。先不加 `--confirm`，只在自己的電腦上預覽，不會送出：

```bash
uv run python scripts/comic.py create --prompt-file prompts/comic.txt -n NB_ID
```

確認後加上 `--confirm`，每一行都會用到額度。送出後會等到完成，再自動下載到 `output/`：

```bash
uv run python scripts/immersive.py create --prompt-file prompts/immersive.txt -n NB_ID --confirm
uv run python scripts/comic.py create --prompt-file prompts/comic.txt -n NB_ID --confirm
uv run python scripts/website.py create --prompt-file prompts/website.txt -n NB_ID --confirm
```

等待中斷時**不要重送**，用畫面上的素材 ID（`TASK_ID`）接續：

```bash
uv run python scripts/comic.py status TASK_ID -n NB_ID --wait
uv run python scripts/comic.py download TASK_ID -n NB_ID
```

## 8. 交付前檢查

- [ ] 播種 3 月 23 日、採收 10 月 12 日，共 203 天
- [ ] 目標 500 公斤、實際 430 公斤、七十多年前 37.6 公斤，單位都是公斤
- [ ] 17.5 個棉包、一千多個三通、吐絮率超過 95%
- [ ] 除草由拖拉機完成，無人機負責後續植保噴灑
- [ ] 沒有印度、美國的比較
- [ ] 公開分享前，確認來源的使用授權，並標示插圖或語音由 AI 產生
