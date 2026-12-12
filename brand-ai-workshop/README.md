# 品牌的 AI 內容力｜社群、短影音與一頁式網站速成

2026-12-12（六）14:30–16:30（14:00 報到）· 台北市松山區南京東路五段 188 號 6F-5（捷運南京三民站 2 號出口）
講者 Ian Wu · 安心用 AI 講師 Blake（metabiz）· 主辦 亞立詩（核銷用講座）

42 頁。底稿是根目錄的 `ai-training.html`（AI Training 版 deck），講課頁照搬，另加開場、三段實踐、互動頁和收尾。

## 檔案

| 路徑 | 內容 |
|---|---|
| `index.html` | 簡報（產出物，不要手改） |
| `src/new-slides.html` · `src/workshop.css` · `src/workshop.js` | 新頁、樣式、#頁碼跳頁與倒數計時 |
| `src/build.py` | 重建：`python3 brand-ai-workshop/src/build.py`；頁序在 `ORDER` |
| `demo/index.html` | Vibe Coding 備案範例：虛構品牌「山嵐茶研所」一頁式網站 |
| `prompts.html` | 學員掃 QR 帶走的 prompt 合集（可一鍵複製） |
| `img/` | 範例網站截圖、QR code（demo、prompts、IG @accucrazy.eth） |

共用素材（影片、Agent 圖、Canva 頁）引用根目錄 `../img/`，沒有複製。

## 操作

- ←/→、PageUp/PageDown、簡報筆都可翻頁；`B` 黑屏；`F5` 全螢幕。
- 網址加 `#頁碼` 直接跳頁，例如 `index.html#36`。
- 第 34 頁倒數 5:00 進頁自動開始；點一下暫停／繼續，雙擊重來。
- 第 23、28 頁有影片（`♪ 點影片開聲`），開場前先在會場電腦測一次聲音。

## 流程與互動點（📸 = 拍照時刻）

| 時間 | 頁 | 內容 | 互動 |
|---|---|---|---|
| 14:00 | 1–2 | 封面、今日流程（報到時投在螢幕上） | |
| 14:30 | 3 | 交棒 Blake：安心用 AI（Blake 用自己的簡報） | |
| 15:00 | 4–6 | 講者介紹、Accucrazy、NVIDIA 夥伴牆 | |
| | 7 | 暖身：你用 AI 走到哪一步？ | 📸 全場舉手 |
| 15:05 | 8–17 | PART 01 我與 AI 的第一次接觸（Canva 8 頁）→ 三個痛點 = 三個實踐 | |
| | 18 | 接續 Blake：四條安心守則 | |
| 15:20 | 19–23 | 實踐 ① Moana、Culture Listening、Threads 熱榜、嘟嘟嘟案例 | |
| | 24–25 | 文案五零件 → 現場出題，Claude 寫 3 版 | 📸 舉手投票 A/B/C |
| 15:40 | 26–31 | 實踐 ② Banana、Motion Lab、好肖嗎四支片、兩個月 34 萬+ 觀看（12/12 更新）、內容飛輪 | |
| | 32–34 | 社群圖公式、三幕企劃卡 → 分組 5 分鐘 | 📸 分組討論、兩組上台 |
| 16:00 | 35–38 | 實踐 ③ Vibe Coding、網站 prompt、Claude 五步驟 | |
| | 39 | 請一位學員上台，現場做他的品牌網站 | 📸 上台學員＋全場舉手機掃 QR |
| | 40 | 備案：山嵐茶研所範例＋QR | 📸 掃 QR |
| 16:20 | 41–42 | 三組 prompt（掃 QR 帶走）→ Q&A → 大合照 | 📸 大合照（課名在螢幕上） |

## 現場 demo 小抄

1. 第 25 頁：打開 claude.ai，用第 24 頁的五零件 prompt，把學員喊的商品和梗填進去，要求「走心、搞笑、乾貨各一版」。
2. 第 39 頁：貼第 37 頁的網站 prompt，換成學員的品牌。改兩三輪後按 Publish，在 Chrome 網址列「分享 → 建立 QR code」投上螢幕讓大家掃。
3. 網路不穩：跳第 40 頁，用事先做好的山嵐茶研所。

## 注意

- 第 40、41 頁的 QR 指向 GitHub Pages（`accucrazy.github.io/turncloud-presentation/brand-ai-workshop/…`），push 之後才打得開。
- 從原 AI Training deck 拿掉的頁：Framework（14）、Pandora 人物＋demo（15–16）、API vs MCP（17）、Stacey（28）、地端 BananaRTX／算力主權（29–33）。要加回去，在 `src/build.py` 的 `ORDER` 加 `("orig", n)` 再重建。
