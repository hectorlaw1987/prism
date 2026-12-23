# DS03　證據索引

截圖均為 **OBSERVED**，尺寸、取樣時間和讀到的 DOM/CSS 欄為 **MEASURED**。瀏覽器為 Headless Chromium 151.0.7922.34，DPR 1 尺寸模擬；390 px 啟用觸控模擬。PNG 保留完整視窗，位置可捲到代表性內容。依同一香港時區 +08:00 記錄取樣時間，與原始發表或資料年份分開。

CSS 欄順序依欄首。字型是瀏覽器回報的字族清單，非逐字形辨認。前背景是該元素 computed color/background-color，透明元素須與祖先或畫布合成。網格欄列 gap 和 template columns，間距列 padding/margin；未暴露的狀態標 NOT_AVAILABLE。SVG 邊界、圖像、iframe 與 Canvas 的大小各自以其元素盒量測。數字屬所見狀態，未外推模板常數。0 × 0 的圖形容器是 DOM 內隱藏的備援節點，實際顯示的 SVG 另有盒尺寸。寬 1 px 的輔助標題數值屬 DOM 節點，圖像或嵌入的可見大標題未量測。

**MEASURED** 的媒體查詢只取可讀的頂層 CSS 規則樣本，涉及整頁且不必然是個案元件的閾值。**DOCUMENTED** 為所連第一方文字。**VISUALLY_ESTIMATED** 用於圖面色名、密度及排列變化。**NOT_AVAILABLE** 為同源隔離或 Canvas／位圖內部無 CSS 資料、未命中元素，或未測得腳本時間。CSS 的 0s 為取樣值，無法推論整頁沒有動態。

## DS03-C01　World’s Biggest Data Breaches & Hacks — Information is Beautiful

出版者 Information is Beautiful。

### DS03-C01-S

**OBSERVED** 與 **DOCUMENTED**。事件圖、資料入口、資料門檻與出版方署名。 [World’s Biggest Data Breaches & Hacks — Information is Beautiful](https://informationisbeautiful.net/visualizations/worlds-biggest-data-breaches-hacks/) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS03-C01-D

**OBSERVED**。年代、圈形規模、大小量綱、色彩與類別篩選入口。 [截圖](evidence/DS03-C01-desktop.png)。

**MEASURED**：2026-12-23T15:12:04.363+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 114 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 1440 × 7238.09 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 H1 | 1 × 37 | sans-serif／32px／700／normal | rgb(79, 79, 86) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／21.44px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 IFRAME#iFrameResizer0 | 1380 × 4016 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | inline／relative／normal／none／0px／0px／0px | all／0s／ease／1s／ease-in-out |

**MEASURED** 全頁寬度查詢樣本：(min-width: 801px), (min-width: 1025px), (min-width: 1441px), screen and (min-width: 640px), screen and (min-width: 800px), screen and (min-width: 1024px), screen and (min-width: 1281px)。跨來源不可讀樣式表共 1 張。
擷取時記錄的 frame URL 為 `https://vizsweet.com/api/embed/8c5feaaaa7a9f978`。3A.1 直接存取回傳 HTTP 404。從[公開案例頁](https://informationisbeautiful.net/visualizations/worlds-biggest-data-breaches-hacks/)進入可嘗試補拍，歷史嵌入狀態仍待核驗。原視窗樣本未判讀跨來源 frame 內部的 CSS。

### DS03-C01-T

**OBSERVED**。年代、圈形規模、大小量綱、色彩與類別篩選入口。 [截圖](evidence/DS03-C01-tablet.png)。

**MEASURED**：2026-12-23T15:08:22.801+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 80 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 1024 × 5178.67 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 H1 | 1 × 37 | sans-serif／32px／700／normal | rgb(79, 79, 86) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／21.44px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 IFRAME#iFrameResizer0 | 976 × 2016 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | inline／relative／normal／none／0px／0px／0px | all／0s／ease／1s／ease-in-out |

### DS03-C01-M

**OBSERVED**。年代、圈形規模、大小量綱、色彩與類別篩選入口。 [截圖](evidence/DS03-C01-mobile.png)。

**MEASURED**：2026-12-23T15:08:22.763+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 72 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 390 × 6942.09 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 H1 | 1 × 37 | sans-serif／32px／700／normal | rgb(79, 79, 86) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／21.44px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 IFRAME#iFrameResizer0 | 354 × 2516 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | inline／relative／normal／none／0px／0px／0px | all／0s／ease／1s／ease-in-out |

### DS03-C01-BEFORE

**OBSERVED**。未選篩選的氣泡圖。 [截圖](evidence/DS03-C01-before.png)。**MEASURED**：2026-12-23T15:12:05.782+08:00，1440 × 900 CSS px，DPR 1。

### DS03-C01-DURING

**OBSERVED**。按住 filter 控制。 [截圖](evidence/DS03-C01-during.png)。**MEASURED**：2026-12-23T15:12:07.470+08:00，1440 × 900 CSS px，DPR 1。

### DS03-C01-AFTER

**OBSERVED**。打開 sector / method 清單。 [截圖](evidence/DS03-C01-after.png)。**MEASURED**：2026-12-23T15:12:09.306+08:00，1440 × 900 CSS px，DPR 1。

### DS03-C01-FILTERED

**OBSERVED**。選取 finance，非選項變淡縮小，並出現 Reset。 [截圖](evidence/DS03-C01-filtered.png)。**MEASURED**：2026-12-23T15:12:12.168+08:00，1440 × 900 CSS px，DPR 1。

## DS03-C02　The Billion Dollar Gram — Information is Beautiful

出版者 Information is Beautiful。

### DS03-C02-S

**OBSERVED** 與 **DOCUMENTED**。最新版與舊版入口、資料連結、VizSweet 署名和資訊來源。 [The Billion Dollar Gram — Information is Beautiful](https://informationisbeautiful.net/visualizations/the-billion-dollar-gram/) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS03-C02-D

**OBSERVED**。靜態矩形面積構圖、類別圖例及行動重排。 [截圖](evidence/DS03-C02-desktop.png)。

**MEASURED**：2026-12-23T15:08:34.662+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 4155 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 1440 × 6613.47 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 IMG | 1280 × 827.5 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px 50px／0px | all／0s／ease／0s／ease |

**MEASURED** 全頁寬度查詢樣本：(min-width: 801px), (min-width: 1025px), (min-width: 1441px), screen and (min-width: 640px), screen and (min-width: 800px), screen and (min-width: 1024px), screen and (min-width: 1281px)。跨來源不可讀樣式表共 1 張。

### DS03-C02-T

**OBSERVED**。靜態矩形面積構圖、類別圖例及行動重排。 [截圖](evidence/DS03-C02-tablet.png)。

**MEASURED**：2026-12-23T15:08:35.305+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 5431 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 1024 × 7704.23 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 IMG | 976 × 630.97 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS03-C02-M

**OBSERVED**。靜態矩形面積構圖、類別圖例及行動重排。 [截圖](evidence/DS03-C02-mobile.png)。

**MEASURED**：2026-12-23T15:08:35.595+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 8213 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 390 × 11009.38 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 IMG | 354 × 669.3 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

## DS03-C03　Colours in Cultures — Information is Beautiful

出版者 Information is Beautiful。

### DS03-C03-S

**OBSERVED** 與 **DOCUMENTED**。公開出版圖、來源列表、設計研究署名及資料連結。 [Colours in Cultures — Information is Beautiful](https://informationisbeautiful.net/visualizations/colours-in-cultures/) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS03-C03-D

**OBSERVED**。環形色塊、文化及概念索引，行動圖按寬度縮放。 [截圖](evidence/DS03-C03-desktop.png)。

**MEASURED**：2026-12-23T15:07:03.210+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 174 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 1440 × 2963.69 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 H1 | 1 × 37 | sans-serif／32px／700／normal | rgb(79, 79, 86) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／21.44px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 IMG | 1280 × 889.27 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px 50px／0px | all／0s／ease／0s／ease |

**MEASURED** 全頁寬度查詢樣本：(min-width: 801px), (min-width: 1025px), (min-width: 1441px), screen and (min-width: 640px), screen and (min-width: 800px), screen and (min-width: 1024px), screen and (min-width: 1281px)。跨來源不可讀樣式表共 1 張。

### DS03-C03-T

**OBSERVED**。環形色塊、文化及概念索引，行動圖按寬度縮放。 [截圖](evidence/DS03-C03-tablet.png)。

**MEASURED**：2026-12-23T15:07:03.384+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 140 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 1024 × 2731.66 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 H1 | 1 × 37 | sans-serif／32px／700／normal | rgb(79, 79, 86) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／21.44px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 IMG | 976 × 678.06 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS03-C03-M

**OBSERVED**。環形色塊、文化及概念索引，行動圖按寬度縮放。 [截圖](evidence/DS03-C03-mobile.png)。

**MEASURED**：2026-12-23T15:07:03.384+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 132 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.wp-singular.visualizations-template-default.single | 390 × 3583.56 | sans-serif／16px／400／normal | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0.75s／linear |
| 視窗內標題 H1 | 1 × 37 | sans-serif／32px／700／normal | rgb(79, 79, 86) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／21.44px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 IMG | 354 × 245.94 | "IBM Plex Sans", -apple-system, "system-ui", "Segoe UI", Roboto, Helvetica, Arial, sans-serif／16px／400／normal | rgb(36, 39, 49) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

證據僅作本機查核。請以原始頁、設計擷取及互動紀錄一併判讀。
