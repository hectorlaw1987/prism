# Phase 3A 驗收稽核

## 儲存庫與範圍

位置 `/Users/hector/Developer/prism`。本機 Git 分支為 `main`，尚未提交，文件為未追蹤，證據 PNG 受忽略規則保護。未設定遠端。除了瀏覽器和文件產生暫存，寫入的專案內容皆在 PRISM。本次涵蓋三個來源、九案、37 份畫面：每案三種尺寸共 27、互動附加 10（3＋3＋4）。含 37 條建議規則、10 類選圖意圖、5 種敘事模式及 7 種互動規格。

## G01–G20

| Gate | 狀態 | 驗證與位置 |
|---|---|---|
| G01 | PASS | Git 根目錄為指定新目錄，分支 main，獨立的 .git。 |
| G02 | PASS | [風格登錄](../../governance/STYLE_REGISTRY.md)依序保留七個 ID 與核准名稱。 |
| G03 | PASS | [Phase 1 原始評分](../../governance/AESTHETIC_DNA.md)含全部 30 筆並重算。 |
| G04 | PASS | [來源登錄](SOURCE_REGISTRY.md)含指定三站；流程、授權及標準是輔助文件。 |
| G05 | PASS | [選案](CASE_SELECTION.md)與各來源案例章節一對一，各三案。 |
| G06 | PASS | 各案可由證據索引查到精確 URL、發布狀態及香港時間的截圖時間戳。 |
| G07 | PASS | 各案三種代表證據 1440×900、1024×768、390×844；PNG 實際像素尺寸已查核。 |
| G08 | PASS | OWID 說明展開、Pudding 面板切換、IIB 類別篩選各有前／中／後證據。 |
| G09 | PASS | [研究方法](../../governance/RESEARCH_PROTOCOL.md)與證據索引區分實測、文件、目測與不可用。未將外層盒量視為內部圖面。 |
| G10 | PASS | [規則](../../design-system/data-storytelling/DESIGN_RULES.md)共 37 條，皆標 PROPOSED，附案例與證據錨點。 |
| G11 | PASS | [選圖](../../design-system/data-storytelling/CHART_SELECTION.md)涵蓋十類意圖與不適用選擇。 |
| G12 | PASS | [敘事](../../design-system/data-storytelling/NARRATIVE_PATTERNS.md)共五條流程與可查案例。 |
| G13 | PASS | [互動](../../design-system/data-storytelling/INTERACTION_PATTERNS.md)共七個規格，含狀態、輸入、回饋及備援。 |
| G14 | PASS | [資料完整性](../../design-system/data-storytelling/DATA_INTEGRITY.md)含規模、單位、缺值、金額、狀態、來源、區間和一致性。 |
| G15 | PASS | [無障礙](../../design-system/data-storytelling/ACCESSIBILITY.md)制定 WCAG 2.2 AA 目標與測試方式。成品符合性未測。 |
| G16 | PASS | [實作評估](../../design-system/data-storytelling/IMPLEMENTATION_NOTES.md)比較七項候選工具／技術，附尺寸口徑及最小方案。 |
| G17 | PASS | 各站來源檔案記錄重用條款。PNG 留本機；沒有複製網站原始碼或對外散布素材。 |
| G18 | PASS | 交付清單只有研究、治理、規格、證據與 Git 忽略規則，未安裝套件。 |
| G19 | PASS | 無其他專案或使用者文件的持久改動。暫存瀏覽器與驗證檔不屬交付。 |
| G20 | PASS | 本機無遠端設定，未建立遠端、推送或部署。 |

## 資料品質與未驗證項目

公開網站可能彼此獨立更新，保留每案快照並分列頁面日期、分析年份及資料修訂日。無原始出版日期標 UNVERIFIED；公開授權可追溯的事實與版權待確認項目分列。IIB 案例的 VizSweet iframe、靜態圖內的字型和 Canvas 圖層無法從本取樣直接量測。DOM 的範圍值與樣式只適用取樣點，部分站點的媒體閾值只在全頁規則中查到。Yard-sale 的 sticky 時機、完整鍵盤及讀屏、真機和跨引擎都待後續審查，不能從桌面模擬推得符合性。

## 交付檔案

- 儲存庫入口為 `README.md`、`AGENTS.md`、`ROADMAP.md`、`.gitignore`。
- `governance/` 有四份專案治理文件。
- `research/phase-3a/` 除四份綜合研究文件外，三個來源各有六個 Markdown 與一個 evidence 目錄。
- `design-system/data-storytelling/` 有七份共用規格。
- 合計 36 份 Markdown、一份忽略規則和 37 張本機 PNG。

## 下一個任務

由 Hector 與 ChatGPT 審查本階段證據、優先規則及未決問題。完成兩方檢閱前，保留目前工作目錄狀態，不建立檢查點、提交或展開 Phase 3B。
