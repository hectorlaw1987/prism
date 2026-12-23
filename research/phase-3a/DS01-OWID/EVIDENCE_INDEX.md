# DS01　證據索引

截圖均為 **OBSERVED**，尺寸、取樣時間和讀到的 DOM/CSS 欄為 **MEASURED**。瀏覽器為 Headless Chromium 151.0.7922.34，DPR 1 尺寸模擬；390 px 啟用觸控模擬。PNG 保留完整視窗，位置可捲到代表性內容。依同一香港時區 +08:00 記錄取樣時間，與原始發表或資料年份分開。

CSS 欄順序依欄首。字型是瀏覽器回報的字族清單，非逐字形辨認。前背景是該元素 computed color/background-color，透明元素須與祖先或畫布合成。網格欄列 gap 和 template columns，間距列 padding/margin；未暴露的狀態標 NOT_AVAILABLE。SVG 邊界、圖像、iframe 與 Canvas 的大小各自以其元素盒量測。數字屬所見狀態，未外推模板常數。0 × 0 的圖形容器是 DOM 內隱藏的備援節點，實際顯示的 SVG 另有盒尺寸。寬 1 px 的輔助標題數值屬 DOM 節點，圖像或嵌入的可見大標題未量測。

**MEASURED** 的媒體查詢只取可讀的頂層 CSS 規則樣本，涉及整頁且不必然是個案元件的閾值。**DOCUMENTED** 為所連第一方文字。**VISUALLY_ESTIMATED** 用於圖面色名、密度及排列變化。**NOT_AVAILABLE** 為同源隔離或 Canvas／位圖內部無 CSS 資料、未命中元素，或未測得腳本時間。CSS 的 0s 為取樣值，無法推論整頁沒有動態。

## DS01-C01　Life expectancy

出版者 Our World in Data。

### DS01-C01-S

**OBSERVED** 與 **DOCUMENTED**。期間平均壽命定義、多資料集拼接、例外事件及區域／個體時間範圍。 [Life expectancy](https://ourworldindata.org/grapher/life-expectancy) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS01-C01-D

**OBSERVED**。時間序列、末端標籤、實體比較與來源卡。 [截圖](evidence/DS01-C01-desktop.png)。

**MEASURED**：2026-12-23T15:05:53.520+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.DataPage.exp-latest-data-insights-v1--grid | 1440 × 4463.89 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 925.25 × 30 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／25px／600／30px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.chart.GrapherWithFallback__fallback | 0 × 0 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 40px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 957.25 × 409 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／16px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

**MEASURED** 全頁寬度查詢樣本：(max-width: 768px), (min-width: 769px), (max-width: 960px), (min-width: 961px), (max-width: 1280px), (min-width: 1281px), (max-width: 849px), (max-width: 849px) and (min-width: 961px), (min-width: 850px), only screen and (max-width: 1280px), only screen and (max-width: 960px), only screen and (max-width: 768px)。跨來源不可讀樣式表共 0 張。

### DS01-C01-T

**OBSERVED**。時間序列、末端標籤、實體比較與來源卡。 [截圖](evidence/DS01-C01-tablet.png)。

**MEASURED**：2026-12-23T15:05:53.619+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.DataPage.exp-latest-data-insights-v1--carousel | 1024 × 4243.02 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 698 × 30 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／25px／600／30px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.chart.GrapherWithFallback__fallback | 0 × 0 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 40px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 730 × 301 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／16px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS01-C01-M

**OBSERVED**。時間序列、末端標籤、實體比較與來源卡。 [截圖](evidence/DS01-C01-mobile.png)。

**MEASURED**：2026-12-23T15:05:53.379+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.DataPage.exp-latest-data-insights-v1--carousel | 390 × 5228.7 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 340 × 19.8 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／18px／600／19.8px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.chart.GrapherWithFallback__fallback | 0 × 0 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 40px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 370 × 315 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／14px／400／14px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS01-C01-BEFORE

**OBSERVED**。說明卡收合。 [截圖](evidence/DS01-C01-before.png)。**MEASURED**：2026-12-23T15:05:54.039+08:00，1440 × 900 CSS px，DPR 1。

### DS01-C01-DURING

**OBSERVED**。畫面差異集中在 Show more 字樣區域。原擷取紀錄記為按住；單張圖不足以獨立確認按壓事件或動畫時序。 [截圖](evidence/DS01-C01-during.png)。**MEASURED**：2026-12-23T15:05:54.112+08:00，1440 × 900 CSS px，DPR 1。

### DS01-C01-AFTER

**OBSERVED**。放開後看見更完整的指標說明。 [截圖](evidence/DS01-C01-after.png)。**MEASURED**：2026-12-23T15:05:54.589+08:00，1440 × 900 CSS px，DPR 1。

## DS01-C02　CO₂ emissions per capita vs. GDP per capita, 2022

出版者 Our World in Data。

### DS01-C02-S

**OBSERVED** 與 **DOCUMENTED**。圖說與圖腳交代 2011 年價格、人均 CO₂ 指標與排除土地使用變化。 [CO₂ emissions per capita vs. GDP per capita, 2022](https://ourworldindata.org/grapher/co2-emissions-vs-gdp) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS01-C02-D

**OBSERVED**。雙對數散佈、幣值基年、國家點及區域顏色。 [截圖](evidence/DS01-C02-desktop.png)。

**MEASURED**：2026-12-23T15:05:58.776+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 64 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.StandaloneGrapherOrExplorerPage.exp-latest-data-insights-v1--carousel | 1440 × 6830.08 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 697.25 × 30 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／25px／600／30px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.js--hide-if-js-disabled | 1250 × 725 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | flex／relative／normal／none／0px／0px 95px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 729.25 × 340 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／16px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

**MEASURED** 全頁寬度查詢樣本：(max-width: 768px), (min-width: 769px), (max-width: 960px), (min-width: 961px), (max-width: 1280px), (min-width: 1281px), (max-width: 849px), (max-width: 849px) and (min-width: 961px), (min-width: 850px), only screen and (max-width: 1280px), only screen and (max-width: 960px), only screen and (max-width: 768px)。跨來源不可讀樣式表共 0 張。

### DS01-C02-T

**OBSERVED**。雙對數散佈、幣值基年、國家點及區域顏色。 [截圖](evidence/DS01-C02-tablet.png)。

**MEASURED**：2026-12-23T15:05:58.702+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 64 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.StandaloneGrapherOrExplorerPage.exp-latest-data-insights-v1--carousel | 1024 × 6745.55 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 764 × 24 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／20px／600／24px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.js--hide-if-js-disabled | 1024 × 593 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | flex／relative／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 794 × 276 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／16px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS01-C02-M

**OBSERVED**。雙對數散佈、幣值基年、國家點及區域顏色。 [截圖](evidence/DS01-C02-mobile.png)。

**MEASURED**：2026-12-23T15:05:58.841+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 56 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.StandaloneGrapherOrExplorerPage.exp-latest-data-insights-v1--carousel | 390 × 10335.39 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 356 × 34.09 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／15.5px／600／17.05px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.js--hide-if-js-disabled | 390 × 776 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | flex／relative／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 386 × 451 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／14px／400／14px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

## DS01-C03　Share of the population with access to electricity, 2024

出版者 Our World in Data。

### DS01-C03-S

**OBSERVED** 與 **DOCUMENTED**。指標卡說明最低供電定義、World Bank 來源與缺失數值的估計背景。 [Share of the population with access to electricity, 2024](https://ourworldindata.org/grapher/share-of-the-population-with-access-to-electricity) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS01-C03-D

**OBSERVED**。電力涵蓋率色階、No data、時間與比較。 [截圖](evidence/DS01-C03-desktop.png)。

**MEASURED**：2026-12-23T15:06:03.173+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.DataPage.exp-latest-data-insights-v1--carousel | 1440 × 4609.84 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 925.25 × 30 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／25px／600／30px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.chart.GrapherWithFallback__fallback | 0 × 0 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 40px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 957.25 × 433 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／16px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

**MEASURED** 全頁寬度查詢樣本：(max-width: 768px), (min-width: 769px), (max-width: 960px), (min-width: 961px), (max-width: 1280px), (min-width: 1281px), (max-width: 849px), (max-width: 849px) and (min-width: 961px), (min-width: 850px), only screen and (max-width: 1280px), only screen and (max-width: 960px), only screen and (max-width: 768px)。跨來源不可讀樣式表共 0 張。

### DS01-C03-T

**OBSERVED**。電力涵蓋率色階、No data、時間與比較。 [截圖](evidence/DS01-C03-tablet.png)。

**MEASURED**：2026-12-23T15:06:03.171+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.DataPage.exp-latest-data-insights-v1--carousel | 1024 × 4525.97 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 698 × 30 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／25px／600／30px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.chart.GrapherWithFallback__fallback | 0 × 0 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 40px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 730 × 325 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／16px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS01-C03-M

**OBSERVED**。電力涵蓋率色階、No data、時間與比較。 [截圖](evidence/DS01-C03-mobile.png)。

**MEASURED**：2026-12-23T15:06:03.168+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.DataPage.exp-latest-data-insights-v1--carousel | 390 × 6012.03 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1 | 340 × 34.09 | "Playfair Display", Georgia, "Times New Roman", "Liberation Serif", serif／15.5px／600／17.05px | rgb(45, 46, 45) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 案例目標 FIGURE.chart.GrapherWithFallback__fallback | 0 × 0 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／16px／400／25.6px | rgb(29, 61, 99) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 40px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg | 370 × 324 | Lato, "Helvetica Neue", Helvetica, Arial, "Liberation Sans", sans-serif／14px／400／14px | rgb(91, 91, 91) ／ rgb(255, 255, 255) | inline／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

證據僅作本機查核。請以原始頁、設計擷取及互動紀錄一併判讀。
