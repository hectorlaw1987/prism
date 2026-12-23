# DS02 技術可行性

| 案例 | 原生與 SVG／Canvas | 複雜度及擴充 |
|---|---|---|
| C01 | 正常文件流與 sticky 圖、SVG 折線、原生控件、確定種子的本地 JS。 | 中高；長篇動態場景需同步伸縮、滾動與手動重跑。可評估 Scrollama 降低步驟成本。 |
| C02 | 先評估 2D SVG／Canvas 能否傳達地理量。 | 3D 高；WebGL、資料量、端點、合法瓦片、GPU 與手機限制需獨立驗證。保留之後可用的平面和表格版。 |
| C03 | 原生段落、按鈕、兩個內容槽與 CSS 轉場。圖表數值由作者資料重建。 | 低中；面板 history、焦點、相關標題、減少動態和列印皆需明確契約。GSAP 只在確需組合時間線時比較。 |

以本地 SVG、圖說及固定模擬輸入可做離線走讀。WebGL 外部瓦片與授權不利單檔交付。需跨 Chromium、Safari/WebKit、Firefox 與行動實機測 sticky、觸控、Canvas 和焦點。作品技術堆疊與 PRISM 評估分列。 [候選比較](../../../design-system/data-storytelling/IMPLEMENTATION_NOTES.md)。
