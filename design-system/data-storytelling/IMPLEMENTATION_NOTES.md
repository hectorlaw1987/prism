# 實作可行性

以下為技術評估與 **PROPOSED** 輕量路徑。瀏覽器欄是能力評估，支援矩陣仍需按最終版本實測。大小為 2026-12-23 npm 登錄各固定版本的 `dist.unpackedSize`，包含套件的解包內容，未計遞移依賴、運行時壓縮、按需載入或資料體積。Native 與 SVG 的 0 指外部執行時套件。

| 技術 | 能力與複雜度 | 授權及大小 | 離線與瀏覽器 | 可編輯簡報 |
|---|---|---|---|---|
| Native HTML/CSS/JavaScript | 文件流、表格、表單、狀態、IntersectionObserver、原生動態。簡單元件低，複雜製圖高。 | 瀏覽器平台 API，0 B 外部套件 | DOM、SVG、現代 CSS 在主要現行瀏覽器廣泛可用；依能力降級，測 WebView、`file:` 及離線封裝。 | 原生文本及表格可直接編輯，資料可存在本機。 [IntersectionObserver](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API) |
| SVG | 向量圖、精細文字、幾何與可選標記。中等；大點數需效能評估。 | 瀏覽器標準，0 B 外部套件 | 內嵌離線可行，現行 Chrome、Safari、Firefox 可用；外部字體／影像須一併落地。 | 作為可重算、可截取輸出。原稿保留資料與設定。 [SVG](https://developer.mozilla.org/en-US/docs/Web/SVG) |
| Apache ECharts | 常用圖、地圖、縮放、提示、動畫，Canvas/SVG。中；客製渲染與狀態同步另計。 | Apache-2.0，6.1.0 解包 60,297,703 B | 按需打包 renderer 與圖型；地圖資料另供。檢查現行瀏覽器、低階行動裝置、高階效果與匯出。 | 宣告式 options 適合形成可編輯設定；避免將 options 視作永久資料模型。 [功能](https://echarts.apache.org/en/feature.html) · [按需載入](https://echarts.apache.org/handbook/en/basics/import/) · [版本](https://registry.npmjs.org/echarts/6.1.0) |
| D3.js | 明確控制尺度、數據連結、地理投影、布局、轉場。中至高。 | ISC，7.9.2 解包 881,539 B | 打包選用模組與遞移依賴後可離線，瀏覽器取決於底層 SVG/Canvas、DOM 與 ES modules。 | 適合特殊圖型幾何，作者需額外建立結構與操作介面。 [文件](https://d3js.org/getting-started) · [版本](https://registry.npmjs.org/d3/7.9.2) |
| Observable Plot | 標記、分面、尺度、表格轉換與簡易互動。低至中；複雜敘事需要周邊狀態。 | ISC，0.6.19 解包 1,740,448 B | 本地捆綁 Plot 與 D3 等依賴可離線，驗 SVG、ESM 和裝置。 | 適合宣告式分面與探索，需保留 mark 設定及來源資料。 [文件](https://observablehq.com/plot/getting-started) · [版本](https://registry.npmjs.org/@observablehq%2fplot/0.6.19) |
| Scrollama | IntersectionObserver 步驟、進入／離開事件。低至中。 | MIT，3.2.0 解包 369,697 B | 可離線，需可用的 IntersectionObserver 及可捲動環境；無 API 以線性視圖回退。 | 適合報告，投影片採同一步驟 ID 與手動前後操作。 [原始碼與文件](https://github.com/russellsamora/scrollama) · [版本](https://registry.npmjs.org/scrollama/3.2.0) |
| GSAP | 時間線、序列、ScrollTrigger 等。中至高；維護中斷與狀態回復。 | GSAP Standard License，3.15.1 解包 6,274,260 B；審查可編輯工具及分發用途。 | 本地封裝核心及必要插件並保留授權，跨瀏覽器檢查 SVG、行動捲動和減少動態。 | 只作表現層，資料與敘事狀態保留於獨立設定。 [授權](https://gsap.com/community/standard-license/) · [ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) · [版本](https://registry.npmjs.org/gsap/3.15.1) |

## 依模式選最小方案

| 模式 | 足夠時的方案 | 何時擴充 |
|---|---|---|
| 基本趨勢／排名／分布／比較 | HTML 表與 inline SVG，原生表單控制 | 多套尺度與分面考慮 Plot 或選用 D3 模組 |
| 散佈／大量標記 | SVG 加可搜尋資料表；達效能瓶頸才改 Canvas | 多系列、縮放及大量工具功能考慮 ECharts；特殊取樣考慮 D3 |
| 構成／流程 | HTML 排列或簡單 SVG 加原值 | 密集階層與流動需專用版型，考慮 D3 或 ECharts |
| 地理比較 | 本地小型地理資料、SVG 與排序表 | 超大圖層及視角探索再評估 Canvas/WebGL、快取與瓦片授權 |
| 不確定性／情境 | SVG 區間與原生控件、輸出摘要和可重設基準 | 穩定的模型資料與分析才考慮複雜互動套件 |
| 工具提示／切換／年份／揭露／註記 | 原生按鈕、表單及可讀圖說，各控件更新同一狀態 | 大量工具需求經過介面與效能驗證後選用圖表工具 |
| 滾動與轉場 | 正常文件流、sticky、IntersectionObserver、CSS 轉場 | 多步滾動考慮 Scrollama；需編排、多時間線考慮 GSAP 並核對授權 |

可編輯契約先保留語意層：`dataset`、`chartSpec`、`narrativeSteps`、`styleTokens`、`presentationMode`、`interactionState` 和 `fallback`。資料要可替換，動態可取消，任何輸出仍看得到方法與來源。將本機字體、資料、地理資料與圖像分開計量和授權核對。未選定最終技術棧。
