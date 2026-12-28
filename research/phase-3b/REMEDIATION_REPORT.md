# PRISM Phase 3B.1 修正報告

## R01–R03　token、配色與元件

- 將原 49 個提案整理為 **73 primitive、70 semantic、37 component 狀態**。37 組綁定中 12 組由別名共用。保留 45 個既有語意 ID，四個舊主題配色 ID 有明確遷移對照。幾何、字體、動態與色彩按共用架構解析；其他風格自訂值。 [架構](../../governance/TOKEN_ARCHITECTURE.md)
- 使用相對亮度公式，100 組適用的明暗配對全部 PASS；10 組裝飾、停用用途 NOT_APPLICABLE。兩類畫面依賴光效、透明或陰影合成的用途仍為 UNVERIFIED。原 1.42:1 與 1.60:1 配對已排除，暗底青藍按鈕改配深色字。 [配對表](../../design-system/styles/S01-precision-tech/COLOR_PAIRING.md)
- 10 種元件以 37 組角色綁定編排。狀態依元件實際功能選用，焦點環與已選非色彩標記能並存，靜態卡及圖容器由子控件提供互動狀態。 [元件狀態](../../design-system/styles/S01-precision-tech/COMPONENT_PATTERNS.md)

## R04–R05　優先級與排版

30 個規則 ID 保留，**8 MUST、17 SHOULD、4 MAY、1 EXPERIMENTAL**。S01-006 的 MUST 是宣告內容語言，字體備援為建議。S01-028 以 DS-DAT-004 為來源追溯之必要條件、DS-VIS-005 為入口位置建議、DS-INT-006 為必要限定留在主視圖的條件。S01-030 的驗證明確只在採用浮層時核對取值等價。索引更新用語與計數，整檔 1119 個 o200k_base tokens（2777 bytes），與 3B 同一詞彙表及 BPE 方法。 [規則](../../design-system/styles/S01-precision-tech/DESIGN_RULES.md) · [索引](../../design-system/styles/S01-precision-tech/RULE_INDEX.md)

分列 16:9、捲動簡報、互動研究報告的主標，並指定 en、zh-Hant、zh-Hant-HK、zh-Hans、ja、ko 的備援。字級、換行、數值及窄表測例仍待渲染驗證。呈現方式維持同一數值和比較口徑，必要的尺度變動按共用規則明示。 [字體規格](../../design-system/styles/S01-precision-tech/TYPOGRAPHY.md)

## R06　證據界線

| 項目 | OBSERVED／DOCUMENTED 與 INFERRED | PROPOSED 與 UNVERIFIED |
|---|---|---|
| 地域字形 | Raycast 的英文 List 畫面直接顯示窄欄。可由其結構推論文件需支援重排。未能從所存第一方文字確認 CJK 地域備援。 | 宣告語言與建議備援屬 PRISM 規格。繁簡、香港及混排的實際字形待驗。 |
| 工具提示 | List 畫面顯示範例清單。清單文件所述搜尋與分組無法證明圖表提示的鍵盤或觸控行為。 | 由 Phase 3A 繼承等價取值與可關閉要求。產品是否能達到仍待驗。 |
| 減少動態 | Linear 擷取證明普通模式捲動結果。事件紀錄另測媒體標記，兩次操作起點不一致。 | 終態等價為規格要求。單張捲動圖或媒體標記不能驗證等價。 |

## R07　驗收重評

B09、B16 於本輪文檔範圍內恢復 **VERIFIED**。B06、B07、B19 繼續 **PARTIAL**。其餘見 [B01–B20 驗收](AUDIT_REPORT.md)。本機驗證包含 JSON、分層別名與循環、配對數學、索引語句和優先級、檔案與錨點及舊證據雜湊。階段 3A 結論與既有原始證據原樣保留。全站 WCAG、實際元件畫面、CJK 跨平台及連續動態仍待實作驗證。

本階段完成後可送交 CP02 審批。未建立提交。
