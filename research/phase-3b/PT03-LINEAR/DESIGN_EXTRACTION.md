# Linear 設計擷取

| 維度 | 證據與裁決 |
|---|---|
| 色彩 | **OBSERVED**：暗面板與細分隔線、低彩度旁白、密集工作介面與清晰對照。 腳註、區塊與對比先看畫面，再用原始 computed color 和背景確認。alpha 背景須合成，不能當作實際對比值。 |
| 字體 | **MEASURED**：首頁桌面 H1 44px。標題、正文與說明角色分開；詳細 fontFamily、weight、letter spacing、line height 在樣本 JSON。內嵌圖像字型不可由 CSS 推定。 |
| 格線與響應 | **VISUALLY_ESTIMATED**：寬螢幕多區並列，窄版主圖與內容縱向排布，以三視窗對讀。實際元件斷點未測；樣本含寬度、max-width、display、grid 與 flex 屬性。 |
| 元件 | **OBSERVED**：首頁產品截面提供工作區結構；Workbench 將狀態、面板與前後對照集中；Docs 採可掃讀的導航和分類卡。 |
| 深度 | **VISUALLY_ESTIMATED**：以主標、表面區、細線與展示素材形成前後層級。可讀樣本的 border、shadow、opacity 及 transform 儲存在 JSON。 |
| 動態 | **MEASURED**：記錄首頁 hover、Tab、wheel 與媒體模擬時的狀態及可接收到的事件；中途畫面未連續錄影。[操作紀錄](INTERACTION_LOG.md)。 |
| 改寫 | **PROPOSED**：小標籤縮放後易失讀；不得把實際效果、風險與裝飾性徽章混用。 |

[證據索引](EVIDENCE_INDEX.md)。
