# Phase 3B 驗收報告

| Gate | 判定 | 可複查結果 |
|---|---|---|
| B01 | VERIFIED | 根、分支、HEAD、標籤、檔案快照與工作樹已核對。 |
| B02 | VERIFIED | Vercel、Raycast、Linear 第一方資料。 |
| B03 | VERIFIED | 各三件，共九案。 |
| B04 | VERIFIED | 27 張代表性截圖涵蓋全部檢視尺寸。 |
| B05 | VERIFIED | 30 張 PNG 的雜湊、尺寸、唯一性及忽略規則核對。 |
| B06 | PARTIAL | 30 份 CSS JSON 共 205 筆 MEASURED，108 筆角色 NOT_AVAILABLE；首屏未必出現每種元件及實際設定。 |
| B07 | PARTIAL | 三份事件 JSON 共 141 筆接收事件，每站四組探測，另有三張捲動後截圖。Raycast 懸停未驗證可見變化；沒有逐幀或完整前中後截圖及原站全流程動態測試。 |
| B08 | VERIFIED | 原始量測、目測、第一方說明及提案分列。 |
| B09 | VERIFIED | 三層 token 規格，共 73 個 primitive、70 個 semantic、37 個 component 狀態。100 組適用對比門檻的配對達標。 |
| B10 | VERIFIED | 字體與繁簡語系建議，及可運行時的驗證規格。 |
| B11 | VERIFIED | 提出響應格線、縮放及內容斷點，原站精確斷點留待驗證。 |
| B12 | VERIFIED | 按鈕、卡、數值、徽章、導航、表格及展示模式。 |
| B13 | VERIFIED | 動態時序提案與減少動態替代規格，並區分真實執行。 |
| B14 | VERIFIED | 16:9、捲動、互動報告分別定義。 |
| B15 | VERIFIED | 30 條唯一規則。 |
| B16 | VERIFIED | 30 個 ID 保留，8 MUST、17 SHOULD、4 MAY、1 EXPERIMENTAL。S01-006 與 S01-028 內分列必要條件與建議用法。無障礙實測限制已標記。 |
| B17 | VERIFIED | 整檔 1119 個 o200k_base tokens（2777 UTF-8 bytes），以同一公開詞彙表與 BPE 合併量度。 |
| B18 | VERIFIED | 共用 Data Storytelling 與設計衝突有對應規則。 |
| B19 | PARTIAL | 本機證據保留限制、Geist 和 Noto 連結已記載；其餘品牌素材整頁再分發權未確認。 |
| B20 | VERIFIED | 本次檢查範圍為 PRISM 交付、Git 及隔離暫存；原有檔案未改，僅擴充 .gitignore。未提交、部署或設定遠端。不推論全機或外部服務歷史。 |

## 剩餘研究限制

同一 Chromium 的三種模擬 CSS 尺寸，無真機、其他瀏覽器、讀屏或 WCAG 符合性結論。各來源細小圖層、實際字形 fallback、精確斷點及完整操作時序仍待驗。色值若來自透明區或主體之外，對比依最終組合另測。

Phase 3A 的檔案與 37 張證據保持原雜湊。[基線快照](BASELINE_REPORT.md) · [證據清單](EVIDENCE_MANIFEST.json)。本階段可交審閱，等待 Hector 與 ChatGPT 審查後決定檢查點。

3B.1 的變更、對比矩陣及證據界線見 [修正報告](REMEDIATION_REPORT.md)。
