---
outline: 2
---

<script setup>
import { withBase } from 'vitepress'
const f = (name) => withBase(`/examples/${name}`)
const pages = (kind, n) => Array.from({ length: n }, (_, i) => f(`preview/${kind}-${String(i + 1).padStart(2, '0')}.webp`))
</script>

# 成品範例

這些素材都用[範例資料](https://github.com/gemini960114/ai-workshop-notebooklm/blob/main/source.txt)和這份教學的提示詞做成，可以直接觀看或下載。同樣的提示詞，每次做出來的成品都會不同，你的結果不會和這裡一樣。

::: warning 這是 AI 產生的原始成品
內容沒有逐一修正，可能有錯，請不要直接引用。你可以拿它和範例資料對照，練習找出錯誤。語音、漫畫的對白由 AI 改編，不是當事人原話。
:::

## 成品目錄網頁

把 12 份成品整理成一個網頁，點卡片就能觀看、收聽或下載。這是照教學從頭練習一次的成果，和下面各節的範例是不同批做的。[怎麼做](./guide/showcase#413-把成品整理成一個網頁)

<p class="example-links"><a :href="withBase('/showcase/index.html')" target="_blank">開啟成品目錄網頁</a></p>

## 報告

一份給一般大眾看的重點報告。[怎麼做](./guide/report-slides#44-報告)

<p class="example-links">
  <a :href="withBase('/examples-report')">線上閱讀</a>
  <a :href="f('report.md')" download="天山棉花重點報告.md">下載 Markdown（12 KB）</a>
</p>

## 簡報

10 頁手繪繪本風簡報，由原創角色「沙沙」帶路。下圖是 NotebookLM 的原始版本，可以左右滑動，點圖放大。[怎麼做](./guide/report-slides#45-簡報)

<div class="example-strip" tabindex="0" aria-label="簡報預覽，可左右捲動">
  <a v-for="(src, i) in pages('slide', 10)" :key="src" :href="src" target="_blank"><img :src="src" :alt="`簡報第 ${i + 1} 頁`" width="1280" height="720" loading="lazy"></a>
</div>

<p class="example-links">
  <a :href="f('slides.pptx')" download="跟著沙沙去種棉.pptx">下載原始版（15.7 MB，每頁是一張圖）</a>
  <a :href="f('slides-editable.pptx')" download="跟著沙沙去種棉_可編輯版.pptx">下載可編輯版（11.9 MB，文字可以改）</a>
</p>

## 語音摘要

### 範例 A：雙人 podcast

「菜鳥挑戰天山種棉花」，深入探索格式，約 14 分鐘。[怎麼做](./guide/audio#範例-a深入探索雙人-podcast)

<audio controls preload="none" :src="f('audio-deep-dive.m4a')"></audio>

<p class="example-links"><a :href="f('audio-deep-dive.m4a')" download="菜鳥挑戰天山種棉花.m4a">下載 M4A（10.5 MB）</a></p>

### 範例 D：多角色廣播劇

「強風前夕的百畝棉田夜」，沉浸式格式，約 5 分鐘。[怎麼做](./guide/audio#範例-d沉浸式多角色廣播劇)

<audio controls preload="none" :src="f('audio-drama.m4a')"></audio>

<p class="example-links"><a :href="f('audio-drama.m4a')" download="強風前夕的百畝棉田夜.m4a">下載 M4A（4.6 MB）</a></p>

### 範例 D 進階版：日系動漫風廣播劇

「大風前的百畝棉田」，沉浸式格式，約 8 分鐘。同樣是廣播劇，提示詞多寫了聲線、情緒和音樂風格，可以和上一集比較看看。[怎麼做](./guide/audio#範例-d-進階版沉浸式日系動漫風廣播劇)

<audio controls preload="none" :src="f('audio-drama-2.m4a')"></audio>

<p class="example-links"><a :href="f('audio-drama-2.m4a')" download="大風前的百畝棉田.m4a">下載 M4A（7.9 MB）</a></p>

### 範例 D 指定段落版：有配樂的廣播劇

「大風前的首次滴灌」，沉浸式格式，約 3 分鐘。由 AI agent 用專案附的小程式製作和下載，提示詞指定了段落、角色和配樂。[怎麼做](./guide/audio#沉浸式beta-版怎麼做)

<audio controls preload="none" :src="f('audio-drama-3.m4a')"></audio>

<p class="example-links"><a :href="f('audio-drama-3.m4a')" download="大風前的首次滴灌.m4a">下載 M4A（3.1 MB）</a></p>

::: details 看這一集的提示詞
```text
請製作一集沉浸式廣播劇〈大風前的首次滴灌〉。全程用台灣華語，開場直接從棉田接管的工作切入。整集只有三個聲音：語調平穩的旁白交代時間和作業背景，語速略快的種棉新手用短句問清楚接管的工作，語速稍慢、講話俐落的老王負責分工。把改編對白寫成簡短自然的場景對話，勿仿作任何人的真實聲音，也勿把改編對白當成逐字引述。

只講棉田第一次滴灌。依來源 7:33–11:18 的順序分三段：
第一段，大風預報讓團隊趕著固定地膜、準備通水。
第二段，接管工作包括七個出水樁、七條水帶、一千多個三通，連接一百多條滴灌帶。用一句白話說清楚三通是接頭。老王找附近棉農一起幫工。
第三段，凌晨一點多鋪完管網、打開水，灌溉成效要隔天才知道。通水後就收尾。

全程搭配背景音樂，音量低於人聲，讓對白和數字始終清楚，關鍵數字放慢講。
開場用低沉緊張的配樂，搶接三通時節奏加快，通水後轉為溫暖舒緩，結尾淡出。
加入符合現場的音效：風聲、挖土聲、接管聲、水流聲。
只採用來源記載的事件和數字，避開有疑義的辨識詞，不加未記載的事故或對話細節。片尾用一句話標註「場景聲與對白為改編」。
```
:::

## 資訊圖表

一張直式圖，從播種看到收成。[怎麼做](./guide/charts-quiz#48-資訊圖表)

<a :href="f('infographic.png')" target="_blank"><img class="example-poster" :src="f('preview/infographic.webp')" alt="天山腳下 100 畝棉花種植全紀錄資訊圖表" width="900" height="1600" loading="lazy"></a>

<p class="example-links"><a :href="f('infographic.png')" download="天山棉花資訊圖表.png">下載 PNG（4.9 MB）</a></p>

## 心智圖

四大主幹，點節點可以收合或展開。[怎麼做](./guide/charts-quiz#49-心智圖學習卡與測驗)

<p class="example-links">
  <a :href="f('mind-map.html')" target="_blank">開啟心智圖</a>
  <a :href="f('mind-map.html')" download="天山棉花心智圖.html">下載網頁</a>
  <a :href="f('mind-map.json')" download="天山棉花心智圖.json">下載原始 JSON</a>
</p>

## 學習卡

40 張，點一下翻面看答案。[怎麼做](./guide/charts-quiz#49-心智圖學習卡與測驗)

<p class="example-links">
  <a :href="f('flashcards.html')" target="_blank">開啟學習卡</a>
  <a :href="f('flashcards.html')" download="天山棉花學習卡.html">下載網頁</a>
  <a :href="f('flashcards.json')" download="天山棉花學習卡.json">下載原始 JSON</a>
</p>

## 測驗

10 題，有單選、複選、填空和簡答，作答後會顯示說明。[怎麼做](./guide/charts-quiz#49-心智圖學習卡與測驗)

<p class="example-links">
  <a :href="f('quiz.html')" target="_blank">開啟測驗</a>
  <a :href="f('quiz.html')" download="天山棉花測驗.html">下載網頁</a>
  <a :href="f('quiz.json')" download="天山棉花測驗.json">下載原始 JSON</a>
</p>

## 影片

水彩風格的說明影片「天山腳下的棉花奇蹟」，約 6 分半。[怎麼做](./guide/video-comic-web#410-影片摘要)

<video controls preload="none" playsinline :src="f('video.mp4')" :poster="f('preview/video.webp')"></video>

<p class="example-links"><a :href="f('video.mp4')" download="天山腳下的棉花奇蹟.mp4">下載 MP4（36 MB）</a></p>

## 漫畫

「搶在狂風前通水救棉田」，共 12 頁，可以左右滑動，點圖放大。[怎麼做](./guide/video-comic-web#411-漫畫)

<div class="example-strip" tabindex="0" aria-label="漫畫預覽，可左右捲動">
  <a v-for="(src, i) in pages('comic', 12)" :key="src" :href="src" target="_blank"><img :src="src" :alt="`漫畫第 ${i + 1} 頁`" width="1280" height="720" loading="lazy"></a>
</div>

<p class="example-links">
  <a :href="f('comic.pdf')" target="_blank">線上看 PDF</a>
  <a :href="f('comic.pdf')" download="搶在狂風前通水救棉田.pdf">下載 PDF（16 MB）</a>
</p>

## 網站與網頁簡報

同一份內容的兩種樣子：NotebookLM 做的長網頁，以及請 AI agent 改成的翻頁版（用 ← → 鍵翻頁）。[怎麼做](./guide/video-comic-web#412-網站)

<p class="example-links">
  <a :href="f('website.html')" target="_blank">開啟網站</a>
  <a :href="f('web-slides.html')" target="_blank">開啟網頁簡報</a>
  <a :href="f('website.html')" download="天山棉花網站.html">下載網站</a>
  <a :href="f('web-slides.html')" download="天山棉花網頁簡報.html">下載網頁簡報</a>
</p>
