# NVIDIA RTX Spark Workshop · 通路 × SI 夥伴場

《當算力走到辦公桌的邊緣》（副標：AI PC 到底能幹嘛？）
主辦 NVIDIA · 60 分鐘 · 聽眾：通路、SI（系統整合商）、經銷；不是辦示範日的人，所以不叫他們排示範日 · 講者 Ian Wu

- 簡報：`index.html`（36 頁）── 線上 https://accucrazy.github.io/turncloud-presentation/rtx-spark-workshop/
- 話術卡：`card.html`（簡報裡不再放話術卡的 QR，要給就直接傳連結） ── 算力主權（對三種客人各講一句）、書桌邊邊、示範公式、三支腳本＋可複製的 prompt、五句話術
- 改內容：`src/new-slides.html`、`src/ian.css`、`src/build.py` 的 ORDER（排行榜和兩張月份長條圖的數字也在 build.py）；重建 `python3 rtx-spark-workshop/src/build.py`
- 品牌照官方規範（tpc-brand-guidelines.pages.dev）：左上角用官方 Accucrazy logo（`img/ac-logo-white.svg`，封面淺底用 `img/ac-logo-black.svg`；都是 `../brand/accucrazy/` 原檔只把留白裁掉），不帶中文名、不帶標語；紅色是 Scope Red `#FF4A1A`（`ian.css` 的 `--ia-red`）。
- 版型照 Ian 自己的 AI Talk 簡報：深色底、左上 ACCUCRAZY、紅色方塊標題、一頁一件事、用真實照片和截圖。第 3 頁講者頁的內容和照片沿用 The Pocket Company 官方簡報第 2 頁（beauty-ai、meet-taipei 同一份），改成這份的深色版型；加了「2017 成立 Accucrazy、The Pocket Company／2026 加入騰雲集團（TurnCloud，TPEx: 6870）」兩行。底下三格排 Accucrazy、The Pocket Company、TurnCloud 三個 logo，照品牌規範：Accucrazy 在前、等高、中間一條細線。Accucrazy 和 The Pocket Company 用官方檔（`../brand/accucrazy/accucrazy-logo-deluxe.svg`、`../brand/the-pocket-company/svg/tpc-logo-stack-reverse.svg`），TurnCloud 用 `img/turncloud-mark.png`。倒數計時沿用 `brand-ai-workshop/src/workshop.css`、`workshop.js`。

## 這份在講什麼

概念只用 Ian 平常在講的幾個，中間用 Pandora 的資料撐：

1. **開源追上來了**：音樂生成排行榜第一名是開源的 ACE Music。
2. **AI 進入行銷產業的第一站是 Content Marketing**：文字、音樂、視覺、影像、沉浸式，每一格都要算力。
3. **邊緣運算的「邊緣」，就是書桌邊邊**：就像當年開設計公司桌上要有幾台 iMac。筆電放包包，桌機放書桌邊。
4. **算力主權**：素材是我的、算力是我的、能力是我的，分別對應企業、創作者、AI 玩家。雲端驗證創意，地端量產交付。
5. **你的 Agency 有算力嗎？** 還是只有聚餐吃的牛排上有蒜粒？
6. **一家廣告公司，怎麼開始賣電腦**：Claude Code、Codex 這些前沿模型拿到整台電腦的控制權，AI 不再只是聊天機器人，而是一台用自然語言控制的電腦，一邊控制一邊累積。辦公桌邊的電腦因此變成品牌的 AI 中樞：品牌資料累積在硬碟，透過 Pandora MCP 接上 AI、讓 AI 理解這個世界和文化，再用地端 AI 產生素材。客人用「軟體＋硬體」一起買，高單價的電腦就好談。

## 流程（60 分鐘）

| 時間 | 頁 | 內容 | 互動／拍照 |
|---|---|---|---|
| 00′ | 1–8 | 封面、今天這一小時、講者、NVIDIA 牆、客戶牆、The Pocket Company 五位 AI 員工、「RTX Spark 一開賣我就買了一台」、舉手：客人最常問哪一句 | 📸 舉手 A/B/C/D |
| 05′ | 9–13 | 01 Pandora 聽到的客人：Pandora 是什麼 → 市場在長大（高峰過後平常月份翻倍）→ 客人的問題變了（以前問／現在問，這就是通路和 SI 的位置）→ 三個懷疑、三個回法 | |
| 15′ | 14–25 | 02 算力，走到書桌邊邊：音樂排行榜第一名是開源 → 我們做的 MV（播片段）→ 開源模型聲量 3.5 倍 → 台灣人拿 AI 做歌行銷 → Content Marketing 五格 → 書桌邊邊 → iMac 與 AI 工作站 → 雲端 5/5 被擋 → 算力主權 → 對三種客人各講一句 → 你的 Agency 有算力嗎？ | |
| 36′ | 26–31 | 03 一家廣告公司，怎麼開始賣電腦：AI 不再只是聊天機器人 → 品牌的 AI 中樞（架構圖）→ 好肖嗎（我們自己就這樣用）→ 軟體＋硬體 → 賀成交（Relove 購入 DGX Spark） | |
| 45′ | 32–33 | 04 跟 Accucrazy 一起做：綁在一起賣（一起提案 → 軟硬體導入 → 企業內訓，政府補助可搭配） | |
| 48′ | 34–36 | 五句話術 → e/acc：我們每賣出一台電腦，就是用我們的方法，加速全人類的 AI 發展（掃 IG）→ Q&A、大合照 | 📸 大合照 |

這一版沒有現場實機示範。話術卡上仍保留三支示範腳本和 prompt，給門市自己用。

## 開場前要做

- 第 16 頁的 MV 片段進頁會自動播放，點影片開聲；確認會場音響接得到。
- 第 23 頁的 BananaRTX 影片點了才播，有聲音。
- 第 29 頁第一格的短影音進頁會自動播，有聲音；若靜音，點影片上的喇叭。
- 第 35、36 頁的 QR 都連到 Ian 的 IG（@accucrazy.eth），開場前用手機掃一次確認打得開。

## 數字與出處

- **貼文畫面**：第 13、17、18、24 頁的貼文都做成 Threads（深色）、Instagram、PTT 的樣子，依原文重製，不是截圖。每張都有平台和發文時間（台北時間；PTT 用文章代碼裡的發文時間），帳號和頭像一律隱藏。每張卡片點下去會開原文（新分頁）。Threads 的讚數與留言數是 2026-12-21 用 Pandora 重新抓的，PTT 推文數同日在原文頁重數，Instagram 是 12 月研究時抓的；七則 Threads、四則 PTT 在 12-21 確認原文還在，內文一字不差。原文過長的地方用「……」標出刪節，沒有改字。產生方式：scratchpad 的 `postcards.py` 把卡片 HTML 寫進 `src/new-slides.html`，之後直接改 HTML 即可。

- 第 5 頁客戶牆 `img/clients-logos-v2.jpg`（與 beauty-ai 同一張）；「300+ 品牌」出自 Ian 的講者頁。第 6 頁 AI 員工頭像 `img/agent-*.jpg` 從 The Pocket Company 五張角色圖裁切，Pandora 頭像也用在第 10 頁、第 28 頁架構圖，五個頭像一起放在第 30 頁「軟體」底下。
- 第 10、12、24 頁：Pandora Culture Listening 報告「台灣市場 NVIDIA RTX AI PC 消費者心態與競品比較研究」，2026-12-13 用 Pandora MCP 產出（送出到完成 3 分 52 秒，先即時補爬 Threads 90 篇），貼文期間 2026-09-16 → 12-12，引用 329 篇。第 12 頁「算回本」另外用其他網友的貼文核對過（PTT、IG、Threads），所以只寫到「拿訂閱費跟電腦比」，不寫金額。報告連結等於報告本身，不放進公開檔案。第 10 頁的畫面是 Pandora 介面截圖（另一份報告），不是這份報告。
- 第 11 頁：Pandora 訂閱池關鍵字檢索，台灣，2025-12-13 → 2026-12-12，共 1,357 篇；排除通路與品牌帳號、媒體、股市與政治討論、我們自己的貼文後，2026 年 1–11 月共 841 篇。6 月（COMPUTEX）150 篇、10 月（RTX Spark 開賣）163 篇；1–5 月平均 40 篇，7–9 月與 11 月平均 82 篇。
- 第 13 頁：三個懷疑各配一則真實貼文（Pandora 訂閱池，台灣）：PTT C_Chat 2026-05-18「其實我覺得一般人真的用不到本地AI欸」；PTT Stock 2026-06-04「老黃還是乖乖賣企業用戶就好了，至少他們有錢當盤子」；Instagram 2026-10-10「雖然帳面數據超殺，但效能與續航的真實表現還要等實測」（Surface Laptop Ultra 預購貼文）。頁尾「地端 AI」每月 22 → 218 篇出自 Pandora 社群聆聽，2025-11 → 2026-10。
- 第 15 頁：Artificial Analysis 的 AA-Music-Vocal v1.1 排行榜（2026-12，共 15 個模型，列前 10）。ACE Music v1 1159±16、Suno v6 1147±15，誤差範圍重疊，官方排名區間是 1–2，頁尾照寫。ACE Music 是社群授權，年營收 50 萬美元以下可商用，客人問商用時要講。
- 第 16 頁：好肖嗎 12/14 上架的《打烊了啦》剪 25 秒，另外兩張是《寶特瓶王子》《尾牙沒中》的畫面。歌和人聲是 ACE Music 在我們自己的機器上生成，畫面也是本機生成；雲端只用來寫分鏡文字。
- 第 17 頁：Pandora 訂閱池關鍵字檢索（開源模型、開源大模型、開放權重、open-weight 等），台灣，2025-12-13 → 2026-12-13，共 605 篇；排除股市、政治討論與我們自己的貼文後，2026 年 1–11 月共 441 篇。1–6 月平均 19 篇，7–11 月平均 66 篇（3.5 倍）；7 月 101 篇的高峰主要在談 Kimi K3 開源。引號是 Threads 公開貼文的原文節錄（2026-07，578 讚），不寫帳號。
- 第 18 頁：Pandora 訂閱池，台灣，2025-12 → 2026-12，提到 Suno、AI 音樂、AI 作曲、AI 歌手等的貼文，濾掉誤抓後 314 篇，沒有我們自己的帳號。讚數是抓取當時；「不買單」那一欄照實放，因為台下一定有人看過。
- 第 19 頁：五格都是我們自己機器上的成品，2026-12-21 換掉原本的示意格。文字＝地端微調模型寫的短劇劇本《重生1988：一碗滷肉飯》第一集（`~/Projects/drama-finetune/out/ep1/scripts.jsonl`，原文照錄，「……」是刪節）；影像＝同一份劇本在本機算出的短劇（7 秒片段 `img/c19-drama.mp4`）；音樂＝ACE Music《寶特瓶王子》MV（`img/c19-mv.mp4`）；視覺＝本機生成的貓（`img/c19-cat.jpg`）；分身＝Ian 的 AI 跳舞影片，本機 ComfyUI 產線（`img/c19-ian.mp4`）。影片都靜音循環，進到這頁自動播。原本的 3D 賞屋格拿掉，客戶專案不放。
- 第 22 頁（雲端 5/5 被擋）沿用 AI Training 簡報的實測。
- 第 23–24 頁「算力主權」沿用 AI Training 與 RTX AI PC 講座的概念，第 23 頁右邊是我們之前做的 BananaRTX 影片（`../img/bananartx_spark_fast.mp4`，AI Training 簡報用過，直式 43 秒，點了才播、有聲音）。第 24 頁三句網友原文：企業縮減外部 AI 額度（Threads 2026-10）、「明明沒要多難的指令，但一直被擋」（Threads 2026-10）、「未來下載開源 AI 得過 KYC 能接受嗎？」（PTT 2026-12）。
- 第 27–28 頁（AI 不再只是聊天機器人、品牌的 AI 中樞架構圖）、第 30 頁「軟體＋硬體」是 Ian 的賣法，不是數據。架構圖是頁內的 SVG，改字直接改 `src/new-slides.html` 的 `ai_hub`。第 30 頁不放價格。
- 第 29 頁：好肖嗎（@accubabies）。YouTube 160,598（542 支）、IG 204,982（246 支）、Threads 58,105（535 則），都是 2026-12-14 20:25 用各平台官方 API 抓取，合計 42 萬。產線是我們自己的地端電腦，**不是 RTX Spark 實測**，頁尾已註明。右邊第一格是可以播的短影音《____很壞 嘟嘟嘟》（33 秒、有聲音；`img/c29-dudu.mp4`，由 `../img/haoxiao_dudu.mp4` 轉成 H.264，舊檔是 AV1，有些電腦放不出來）。進頁自動播；瀏覽器擋住聲音時會先靜音播，左上角出現「點喇叭開聲」，點影片上的喇叭就有聲音。
- 規格與價格一律以 NVIDIA 與品牌官方資料為準；簡報不提任何品牌筆電型號。
- 封面：左上 NVIDIA 與 Accucrazy 兩個 logo、The Pocket Company 五位 AI 員工頭像；右邊是 `img/cover-desk.jpg`：辦公桌上，五位 AI 員工小公仔（Pandora、Moana、Banaverse、Adriana、Stacy）圍著筆電和小桌機一起工作。2026-12-22 用本機 MiniMax-H3-Image 生成，五張官方角色圖（`../brand/agents/`）當參考圖，電腦上沒有任何品牌 logo；生成腳本與提示詞在 `src/cover-gen/`。
- 第 31 頁：Relove 購入 NVIDIA DGX Spark 的「賀成交」紅布條與合照，照片由 Ian 提供（已去除照片的拍攝資訊）。
- 第 33 頁「綁在一起賣」：三步驟是一起提案（Pandora 報告）、軟硬體一起導入、企業內訓。只列做法，不列價格；政府補助只講「有合適的補助可以搭配」，不寫計畫名稱和金額。第三格照片取自 12/15 演講影片 7:20。
- 第 35 頁（e/acc，簡報的結論）：電車圖和 e/acc 的三句主張（進步是必然、支持有創意的技術、普及共享不被少數人獨占）出自 Ian 的 AI Talk（Canva 第 12 頁 `../img/canva/ai-talk-12.jpg`，裁成 `img/c35-eacc.jpg`）。右邊三條各接回前面的證據：加速是必然＝第 15 頁排行榜、第 17 頁開源聲量 3.5 倍；支持創意＝第 19 頁五格；不被獨占＝第 23–24 頁算力主權。講法：「e/acc 說 AI 的進步擋不住，而且不該被少數人獨占。開源追上來了，算力正在擴散到每個文創產業，素材、算力、能力都可以是自己的。我們每賣出一台電腦，就是用我們的方法，加速全人類的 AI 發展。」底部紅條最後一句是 Ian 定的：「我們每賣出一台電腦，就是用我們的方法，加速全人類的 AI 發展。」右邊是 Ian 的 IG QR。

## 鍵盤

←／→ 或簡報筆換頁 · F5 全螢幕 · B 黑屏 · 網址加 `#頁碼` 直接跳頁（例：`#31` 賀成交）
