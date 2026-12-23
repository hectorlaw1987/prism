# DS02　證據索引

截圖均為 **OBSERVED**，尺寸、取樣時間和讀到的 DOM/CSS 欄為 **MEASURED**。瀏覽器為 Headless Chromium 151.0.7922.34，DPR 1 尺寸模擬；390 px 啟用觸控模擬。PNG 保留完整視窗，位置可捲到代表性內容。依同一香港時區 +08:00 記錄取樣時間，與原始發表或資料年份分開。

CSS 欄順序依欄首。字型是瀏覽器回報的字族清單，非逐字形辨認。前背景是該元素 computed color/background-color，透明元素須與祖先或畫布合成。網格欄列 gap 和 template columns，間距列 padding/margin；未暴露的狀態標 NOT_AVAILABLE。SVG 邊界、圖像、iframe 與 Canvas 的大小各自以其元素盒量測。數字屬所見狀態，未外推模板常數。0 × 0 的圖形容器是 DOM 內隱藏的備援節點，實際顯示的 SVG 另有盒尺寸。寬 1 px 的輔助標題數值屬 DOM 節點，圖像或嵌入的可見大標題未量測。

**MEASURED** 的媒體查詢只取可讀的頂層 CSS 規則樣本，涉及整頁且不必然是個案元件的閾值。**DOCUMENTED** 為所連第一方文字。**VISUALLY_ESTIMATED** 用於圖面色名、密度及排列變化。**NOT_AVAILABLE** 為同源隔離或 Canvas／位圖內部無 CSS 資料、未命中元素，或未測得腳本時間。CSS 的 0s 為取樣值，無法推論整頁沒有動態。

## DS02-C01　Why the super rich are inevitable

出版者 The Pudding。

### DS02-C01-S

**OBSERVED** 與 **DOCUMENTED**。手錶開場、交易模型、下注與重新分配模擬，及模型來源與批評。 [Why the super rich are inevitable](https://pudding.cool/2022/12/yard-sale/) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS02-C01-D

**OBSERVED**。單回合硬幣實驗：較窮與較富玩家的基線、操作入口及窄版重排。 [截圖](evidence/DS02-C01-desktop.png)。

**MEASURED**：2026-12-23T15:06:08.522+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 25245 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY | 1440 × 33270.63 | "Tiempos Text Web", "Iowan Old Style", "Times New Roman", Times, serif／16px／400／22.4px | rgb(38, 38, 38) ／ rgb(236, 230, 240) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 FIGURE.svelte-110tlqa | 471 × 450 | "National 2 Web"／16px／400／22.4px | rgb(66, 0, 112) ／ rgb(255, 255, 255) | block／relative／normal／none／60px 5px 5px／16px 0px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg.layercake-layout-svg.svelte-17l4rdd | 459 × 383 | "National 2 Web"／16px／400／22.4px | rgb(66, 0, 112) ／ rgba(0, 0, 0, 0) | block／absolute／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

**MEASURED** 全頁寬度查詢樣本：only screen and (max-width: 1400px), only screen and (max-width: 1100px), only screen and (min-width: 500px), only screen and (min-width: 420px), only screen and (min-width: 740px), (max-width: 480px), only screen and (max-width: 640px), only screen and (max-width: 600px), only screen and (max-width: 450px), only screen and (max-width: 400px), only screen and (max-width: 500px), only screen and (max-width: 550px)。跨來源不可讀樣式表共 0 張。

### DS02-C01-T

**OBSERVED**。單回合硬幣實驗：較窮與較富玩家的基線、操作入口及窄版重排。 [截圖](evidence/DS02-C01-tablet.png)。

**MEASURED**：2026-12-23T15:06:08.521+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 21755 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY | 1024 × 29554.03 | "Tiempos Text Web", "Iowan Old Style", "Times New Roman", Times, serif／16px／400／22.4px | rgb(38, 38, 38) ／ rgb(236, 230, 240) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 FIGURE.svelte-110tlqa | 335 × 384 | "National 2 Web"／16px／400／22.4px | rgb(66, 0, 112) ／ rgb(255, 255, 255) | block／relative／normal／none／60px 5px 5px／16px 0px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg.layercake-layout-svg.svelte-17l4rdd | 323 × 317 | "National 2 Web"／16px／400／22.4px | rgb(66, 0, 112) ／ rgba(0, 0, 0, 0) | block／absolute／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS02-C01-M

**OBSERVED**。單回合硬幣實驗：較窮與較富玩家的基線、操作入口及窄版重排。 [截圖](evidence/DS02-C01-mobile.png)。

**MEASURED**：2026-12-23T15:06:08.521+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 22946 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY | 390 × 34794.28 | "Tiempos Text Web", "Iowan Old Style", "Times New Roman", Times, serif／16px／400／22.4px | rgb(38, 38, 38) ／ rgb(236, 230, 240) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 FIGURE.svelte-110tlqa | 370 × 320.72 | "National 2 Web"／16px／400／22.4px | rgb(66, 0, 112) ／ rgb(255, 255, 255) | block／relative／normal／none／60px 5px 5px／4.8px 0px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 svg.layercake-layout-svg.svelte-17l4rdd | 358 × 254 | "National 2 Web"／16px／400／22.4px | rgb(66, 0, 112) ／ rgba(0, 0, 0, 0) | block／absolute／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

## DS02-C02　Human Terrain

出版者 The Pudding。

### DS02-C02-S

**OBSERVED** 與 **DOCUMENTED**。GHSL 資料處理與品質限制、跨期入口，及資料處理範例連結。 [Human Terrain](https://pudding.cool/2018/10/city_3d/) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS02-C02-D

**OBSERVED**。探索視圖：圖柱、高度語義、導覽、年份和資料年代。 [截圖](evidence/DS02-C02-desktop.png)。

**MEASURED**：2026-12-23T15:11:58.019+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.tk-publico | 1440 × 900 | "Times New Roman"／17px／400／normal | rgb(40, 40, 40) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 CANVAS.mapboxgl-canvas | 1440 × 900 | "Helvetica Neue", Arial, Helvetica, sans-serif／12px／400／20px | rgb(40, 40, 40) ／ rgba(0, 0, 0, 0) | block／absolute／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

**MEASURED** 全頁寬度查詢樣本：only screen and (min-width: 30em), (max-width: 1050px), (max-width: 1000px), (max-width: 900px), (max-width: 830px), (max-width: 730px), (max-width: 720px), (max-width: 700px), (max-width: 550px), (max-width: 500px), (max-width: 350px)。跨來源不可讀樣式表共 3 張。

### DS02-C02-T

**OBSERVED**。探索視圖：圖柱、高度語義、導覽、年份和資料年代。 [截圖](evidence/DS02-C02-tablet.png)。

**MEASURED**：2026-12-23T15:11:58.011+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.tk-publico | 1024 × 768 | "Times New Roman"／17px／400／normal | rgb(40, 40, 40) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 CANVAS.mapboxgl-canvas | 1024 × 768 | "Helvetica Neue", Arial, Helvetica, sans-serif／12px／400／20px | rgb(40, 40, 40) ／ rgba(0, 0, 0, 0) | block／absolute／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

### DS02-C02-M

**OBSERVED**。探索視圖：圖柱、高度語義、導覽、年份和資料年代。 [截圖](evidence/DS02-C02-mobile.png)。

**MEASURED**：2026-12-23T15:11:58.198+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY.tk-publico | 390 × 844 | "Times New Roman"／16px／400／normal | rgb(40, 40, 40) ／ rgb(255, 255, 255) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |
| 案例目標 CANVAS.mapboxgl-canvas | 390 × 844 | "Helvetica Neue", Arial, Helvetica, sans-serif／12px／400／20px | rgb(40, 40, 40) ／ rgba(0, 0, 0, 0) | block／absolute／normal／none／0px／0px／0px | all／0s／ease／0s／ease |

## DS02-C03　We had an AI attempt to make a data-driven story like we do at The Pudding

出版者 The Pudding。

### DS02-C03-S

**OBSERVED** 與 **DOCUMENTED**。四階段體驗、分鏡與圖表失敗、報告卡、成品及不存在的資料庫連結。 [We had an AI attempt to make a data-driven story like we do at The Pudding](https://pudding.cool/2024/07/ai/) · [相關第一方資源](SOURCE_PROFILE.md)。

### DS02-C03-D

**OBSERVED**。流程頁開場與成品切換入口，呈現兩個閱讀面板之關係。 [截圖](evidence/DS02-C03-desktop.png)。

**MEASURED**：2026-12-23T15:06:27.311+08:00，1440 × 900 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY | 1440 × 900 | serif／16px／400／22.4px | rgb(0, 0, 0) ／ rgb(253, 244, 216) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1.svelte-14hxxi4 | 640 × 240 | "Atlas Grotesk", -apple-system, "system-ui", Helvetica, Arial, sans-serif／80px／500／80px | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 H2#storyboard.svelte-14hxxi4 | 640 × 44.8 | "Atlas Grotesk", -apple-system, "system-ui", Helvetica, Arial, sans-serif／32px／500／44.8px | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／64px 0px 16px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |

**MEASURED** 全頁寬度查詢樣本：only screen and (max-width: 350px), only screen and (min-width: 550px), screen and (max-width: 600px), (max-width: 600px), (max-width: 1000px)。跨來源不可讀樣式表共 0 張。

### DS02-C03-T

**OBSERVED**。流程頁開場與成品切換入口，呈現兩個閱讀面板之關係。 [截圖](evidence/DS02-C03-tablet.png)。

**MEASURED**：2026-12-23T15:06:25.568+08:00，1024 × 768 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY | 1024 × 768 | serif／16px／400／22.4px | rgb(0, 0, 0) ／ rgb(253, 244, 216) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1.svelte-14hxxi4 | 640 × 240 | "Atlas Grotesk", -apple-system, "system-ui", Helvetica, Arial, sans-serif／80px／500／80px | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 H2#storyboard.svelte-14hxxi4 | 640 × 44.8 | "Atlas Grotesk", -apple-system, "system-ui", Helvetica, Arial, sans-serif／32px／500／44.8px | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／64px 0px 16px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |

### DS02-C03-M

**OBSERVED**。流程頁開場與成品切換入口，呈現兩個閱讀面板之關係。 [截圖](evidence/DS02-C03-mobile.png)。

**MEASURED**：2026-12-23T15:06:26.962+08:00，390 × 844 CSS px，DPR 1，頂層視窗捲動 0 CSS px。

| 元素 | 寬 × 高（CSS px） | 字族／字級／字重／行高 | 前景／背景 | display／position／gap／columns／padding／margin／radius | transition property／duration／timing，animation duration／timing |
|---|---:|---|---|---|---|
| 頁面 body BODY | 390 × 844 | serif／16px／400／22.4px | rgb(0, 0, 0) ／ rgb(253, 244, 216) | block／static／normal／none／0px／0px／0px | all／0s／ease／0s／ease |
| 視窗內標題 H1.svelte-14hxxi4 | 342.39 × 211.19 | "Atlas Grotesk", -apple-system, "system-ui", Helvetica, Arial, sans-serif／48px／500／52.8px | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／16px 0px／0px | all／0s／ease／0s／ease |
| 案例目標 H2#storyboard.svelte-14hxxi4 | 342.39 × 67.19 | "Atlas Grotesk", -apple-system, "system-ui", Helvetica, Arial, sans-serif／24px／500／33.6px | rgb(0, 0, 0) ／ rgba(0, 0, 0, 0) | block／static／normal／none／0px／32px 0px 16px／0px | all／0s／ease／0s／ease |
| 視窗內圖形／嵌入 | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE |

### DS02-C03-BEFORE

本檔與 [DS02-C03-D](#ds02-c03-d) 的 PNG 位元完全相同。依兩筆原始記錄保留檔案及時間，兩者代表同一份影像內容。

**OBSERVED**。流程面板與前往成品控制。 [截圖](evidence/DS02-C03-before.png)。**MEASURED**：2026-12-23T15:06:27.892+08:00，1440 × 900 CSS px，DPR 1。

### DS02-C03-DURING

**OBSERVED**。面板切換進行中，兩個動畫可取樣。 [截圖](evidence/DS02-C03-during.png)。**MEASURED**：2026-12-23T15:06:28.088+08:00，1440 × 900 CSS px，DPR 1。
**MEASURED**：頂層 Web Animations 在取樣時執行 500 ms ease-in-out、300 ms ease。

### DS02-C03-AFTER

**OBSERVED**。到達生成文章，保留返回入口。 [截圖](evidence/DS02-C03-after.png)。**MEASURED**：2026-12-23T15:06:28.936+08:00，1440 × 900 CSS px，DPR 1。

證據僅作本機查核。請以原始頁、設計擷取及互動紀錄一併判讀。
