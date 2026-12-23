# DS03 技術可行性

| 案例 | 原生與 SVG／Canvas | 複雜度及擴充 |
|---|---|---|
| C01 | 原生篩選與搜尋，SVG 按年月與大小標記，小量資料可維持焦點與連結。 | 中高；大量事件以 Canvas 及命中索引提升效能，視覺與表/keyboard 共享篩選。D3 force 或位置模組為候選。 |
| C02 | 用 SVG 或 CSS Grid 建立可重排矩形；附分層資料與版本表。 | 中；類別及數值變動常需要佈局重算，適用 D3 hierarchy 或 ECharts treemap。 |
| C03 | 以資料列欄映射生成矩陣 SVG；按手機尺寸顯示語意表與搜尋。 | 低中；若圓形佈局喪失文字可讀性，優先可編輯矩陣再加畫布。 |

離線需合法素材、字體和自有圖資料。跨來源 VizSweet 嵌入不是可依賴的離線呈現，內部 CSS 與腳本時序未量測。自有 HTML／SVG 可於 Chromium、Firefox、Safari 及列印測驗重排與文字。保留原本色彩語義但使用可核查的編碼與替代內容。 [候選比較](../../../design-system/data-storytelling/IMPLEMENTATION_NOTES.md)。
