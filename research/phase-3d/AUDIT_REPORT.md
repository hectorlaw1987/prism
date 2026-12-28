# Phase 3D 驗收自評

本表為 Phase 3D.1 文件及數學重評，規格仍為 PROPOSED。獨立 High 審查的指定缺口已依[修正報告](REMEDIATION_REPORT.md)處理，規格已獲核准納入 CP04。

| 門檻 | 結果 | 驗收依據與限制 |
|---|---|---|
| D01 基線與治理 | VERIFIED | CP03、本機標籤、上游、初始乾淨狀態及 107 張既有證據均已核對。 |
| D02 核准來源 | PARTIAL | 四品牌均有第一方來源。McKinsey 全部僅文件；FT 主站及 Bain 兩個報告入口 Chrome 受驗證限制。 |
| D03 十二案 | PARTIAL | 四品牌各三案。主樣本 5 案有實質視窗及 7 案只有文件；另有 Bain 2 案同品牌補充。 |
| D04 三視窗 | PARTIAL | 主樣本共 15/36 張，補充案例 6 張，三種尺寸各 7 張。限制頁未列為產品證據。 |
| D05 證據清單 | VERIFIED | path_base 為 research/phase-3d，路徑依清單規則核對，PNG 唯一、在各案 evidence 目錄且雜湊與忽略狀態符合。 |
| D06 原始量測 | PARTIAL | 21 份視窗量測共 91 欄 MEASURED、182 欄 NOT_AVAILABLE，圖表、表格與全站 CSS 覆蓋有限。每筆保留選擇器、computed style、bounding box 和證據 ID。 |
| D07 互動 | PARTIAL | 5 組捲動起訖紀錄中 4 組另有中間事件；FT Start 有點按事件與起訖狀態。未驗其他流程，0 筆限制頁事件採納。 |
| D08 證據分類 | VERIFIED | 逐條校正觀察、文件、類比、提案及未驗證功能；Kinfolk 訂閱片段、FT 行動重疊和 Bain 補充證據均明記界線。 |
| D09 S04 token | VERIFIED | 81 primitive、70 semantic、39 component；兩主題參照及元件別名可解析。 |
| D10 S05 token | VERIFIED | 81 primitive、70 semantic、39 component；兩主題參照及元件別名可解析。 |
| D11 主題與對比 | VERIFIED | 每風格 108 PASS、10 NOT_APPLICABLE、0 FAIL；新增錯誤框及 tooltip 外側宿主用途。透明與混合背景仍 UNVERIFIED。 |
| D12 元件狀態 | VERIFIED | 兩風格明訂選取與聚焦合成、外環宿主、非色彩及可及語意，保留 errorFocusVisible 的完整綁定。 |
| D13 字體與 CJK | VERIFIED | 六個語系映射與金融數值、腳註方案均有規格，實際區域字形待運行驗證。 |
| D14 響應版型 | VERIFIED | 文件涵蓋三類尺寸、局部橫移、線性閱讀，以及圖、註記和矩陣降級。 |
| D15 動態與減少動態 | VERIFIED | 文件涵蓋可選動畫預算、靜態終態、重設、閱讀和鍵盤路徑。 |
| D16 規則數量 | VERIFIED | 每風格 25 條具明確歸因、適用情境及驗證條件，修正旁註讀序和權重重算。 |
| D17 規則及索引 | VERIFIED | 50 個唯一規則 ID，索引與全文一致，索引 o200k_base 為 S04 1,051、S05 1,102。 |
| D18 資料語意 | VERIFIED | 保留四類狀態、資料鍵、口徑、保障及保證性；重大限定與結論同一摘要區或同頁可見。 |
| D19 呈現模式 | VERIFIED | 兩風格保留三模式及七類內容，以不同呈現規格及兩個可獨立判讀的 16:9 文件示例驗收。 |
| D20 跨風格 | VERIFIED | S01–S05 比對及 Phase 3F 契約待整合事項具文件紀錄；執行時切換不在驗證範圍。 |
| D21 授權與安全 | PARTIAL | 第三方 PNG 為本機證據且受 Git 忽略；原始資材無再散布許可。文字檢查涵蓋常見憑證、私人資訊、暫存與外部原始碼，結果受檢查範圍限制。 |
| D22 範圍與 Git | VERIFIED | 核准研究與治理範圍內交付，保留 CP03、舊標籤、上游及全部歷史規格，暫存區乾淨。 |

結案時核對全部 113 份 JSON、134 張忽略中的 PNG 及本次新增文件的本機 Markdown 連結。

合計 **16 VERIFIED、6 PARTIAL、0 FAIL、0 UNVERIFIED**。判定範圍為上述研究、文件與數學查核。Chrome 的 CSS 視窗是模擬視窗，實際跨瀏覽器、真機、讀屏、地域字形、合成對比、完整 WCAG 與運行時切換均待驗證。
