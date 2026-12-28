# Phase 3D.1 指定修正報告

**文件修正通過，可送交 CP04 審批。** CP03 基線為 `f6c90a70728adc342acbb5de880852063d3f2b81`，本機附註標籤為 `prism-v0.3.0`。S04／S05 規格仍為 PROPOSED。

| 範圍 | 修正與理由 |
|---|---|
| S04 歸因 | 核對 25 條規則。Kinfolk C01 是訂閱前片段，正文 selector 為候選，註釋 SECTION 未證實編號；C02 正文段落可作閱讀欄類比。FT Visual Vocabulary 可支持問句導向選圖，390px 版有重疊；Climate Game 只驗到 Start 後目標說明。其他排版、腳註及閱讀進度明列提案。 |
| S05 歸因 | 核對 25 條規則。Bain 主樣本及補充樣本分列，Canvas 量測限外框，診斷只見首題。McKinsey 僅第一方文字。矩陣、責任人、期限、位置、手機順序、重設及高亮為提案。比較依 Phase 3A，保險依 3C.1。 |
| 對比及狀態 | 兩主題逐組重算，錯誤及 tooltip 各補兩個外側宿主。以 3:1 判定，原 token 值維持。選取保留原槽位和非色彩標記，聚焦只加外環；錯誤聚焦保留訊息與錯誤。 |
| 金融限定及分頁 | S05-001／003／024、S04-024 要求足以改變判讀或決策的限定同區／同頁可見，方法可次級揭露。兩套七類呈現表按閱讀任務修訂，各附一份虛構金融案例分頁。 |
| 讀序及權重 | S04-008 明定旁註接在引用段之後，保留鍵盤回返。S05-007 要求重新計算且可解釋，數學上允許排序不變。 |
| Phase 3F | 跨風格文件記錄複合狀態、宿主與共用 Presentation Contract 的同區限定要求。 |

[S04 分頁示例](../../design-system/styles/S04-intelligent-editorial/PAGINATION_EXAMPLE.md) · [S05 分頁示例](../../design-system/styles/S05-strategic-intelligence/PAGINATION_EXAMPLE.md) · [D01–D22 驗收](AUDIT_REPORT.md)

## 最終驗證

| 風格 | Primitive／Semantic／Component | PASS／NOT_APPLICABLE／FAIL | MUST／SHOULD／MAY／EXPERIMENTAL | 索引 o200k_base |
|---|---:|---:|---:|---:|
| S04 | 81/70/39 | 108/10/0 | 4/17/3/1 | 1,051 |
| S05 | 81/70/39 | 108/10/0 | 4/18/2/1 | 1,102 |

核對 134 張 PNG 的清單路徑、證據 ID、實體目錄、SHA-256、尺寸與 Git 忽略狀態，並比對所有原始 PNG、量測及 JSON 清單的修改前後雜湊。113 份 JSON 通過語法與重複鍵檢查，228 個本機 Markdown 連結及其錨點通過核對。兩個分頁示例按各頁逐項核對，S05 加權分數與排序另行重算。前三階段、S01–S03、原始 30 筆評分與七個核准風格不變。驗收為 16 VERIFIED、6 PARTIAL、0 FAIL、0 UNVERIFIED。

六項 PARTIAL 為 D02、D03、D04、D06、D07、D21。保留單一模擬瀏覽器、實際 CJK 字形、鍵盤與輔助技術操作、透明及混合背景合成、授權、執行時切換的限制。
