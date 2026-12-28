# Raycast 設計擷取

| 維度 | 證據與裁決 |
|---|---|
| 色彩 | **OBSERVED**：近黑背景、亮字、紅色氛圍光，以介面錯落及快捷鍵形象凸顯工具。 腳註、區塊與對比先看畫面，再用原始 computed color 和背景確認。alpha 背景須合成，不能當作實際對比值。 |
| 字體 | **MEASURED**：首頁桌面 H1 64px。標題、正文與說明角色分開；詳細 fontFamily、weight、letter spacing、line height 在樣本 JSON。內嵌圖像字型不可由 CSS 推定。 |
| 格線與響應 | **VISUALLY_ESTIMATED**：寬螢幕多區並列，窄版主圖與內容縱向排布，以三視窗對讀。實際元件斷點未測；樣本含寬度、max-width、display、grid 與 flex 屬性。 |
| 元件 | **OBSERVED**：首頁用紅色光集中焦點；AI 將輸入窗與情境並列；List 文件使用多欄導航及深底範例，首屏可見清單畫面。 |
| 深度 | **VISUALLY_ESTIMATED**：以主標、表面區、細線與展示素材形成前後層級。可讀樣本的 border、shadow、opacity 及 transform 儲存在 JSON。 |
| 動態 | **MEASURED**：記錄首頁 hover、Tab、wheel 與媒體模擬時的狀態及可接收到的事件；中途畫面未連續錄影。[操作紀錄](INTERACTION_LOG.md)。 |
| 改寫 | **PROPOSED**：展示圖高彩光適合開場，研究表格需均勻底色；反饋應有文字及非色彩途徑。 |

[證據索引](EVIDENCE_INDEX.md)。
