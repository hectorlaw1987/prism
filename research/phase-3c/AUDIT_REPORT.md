# Phase 3C 驗收

| Gate | 判定 | 檢查 |
|---|---|---|
| C01 | VERIFIED | CP02 基線、治理與過往證據已核對。 |
| C02 | VERIFIED | 四個指定來源有第一方材料。Revolut 只計公開文字，產品視覺與互動未驗。 |
| C03 | VERIFIED | 12 個案例有理由與文件，9 案有實質畫面，Revolut 3 案只有文字案例。 |
| C04 | PARTIAL | 九案各三種實質畫面；Revolut 三案的九個視窗只顯示安全檢查。 |
| C05 | VERIFIED | 40 檔哈希、視窗與索引可核對，其中 10 檔屬存取限制。 |
| C06 | PARTIAL | 30 份可用畫面 JSON，266 筆 MEASURED，204 筆 NOT_AVAILABLE；另十份只量安全檢查頁。 |
| C07 | PARTIAL | 98 筆原始事件中 97 筆來自產品頁，1 筆屬安全檢查焦點事件。三站有懸停、Tab、捲動探測，Revolut 無產品操作。 |
| C08 | VERIFIED | 25 條 S03 規則分列來源證據、推論、提案及待驗；Wise 靜態照和 Revolut 文字的限制明示。 |
| C09 | VERIFIED | S02 分層 JSON 及參照可解析。 |
| C10 | VERIFIED | S03 分層 JSON 及參照可解析。 |
| C11 | VERIFIED | 每風格 108 組適用配對 PASS、10 組 NOT_APPLICABLE、0 組 FAIL。含輸入錯誤文字、圖示、邊框及核對既有焦點配對；合成待驗。 |
| C12 | VERIFIED | 各有 10 種元件、39 組狀態綁定；補明錯誤與焦點同時存在時的槽位，連結三態的底線及焦點行為。 |
| C13 | VERIFIED | 兩風格都有模式排版及六語系備援。 |
| C14 | VERIFIED | 格線、段距、安全區與換欄策略為規格提案。 |
| C15 | VERIFIED | 另列動態預算與減少動態要求。 |
| C16 | VERIFIED | 每風格 25 條規則。 |
| C17 | VERIFIED | 50 個規則 ID、優先級、索引與證據連結核對。S03-021 與 S03-025 以明確語意及狀態驗收。 |
| C18 | VERIFIED | 兩風格引用共用資料敘事規格。 |
| C19 | VERIFIED | 兩風格各覆蓋三模式與七種財務內容。 |
| C20 | VERIFIED | 兼容角色及風格差異對照。 |
| C21 | PARTIAL | PNG 留本機並受忽略。再散布權未獲確認。 |
| C22 | VERIFIED | 本輪為研究文件及隔離暫存，原歷史與 S01 保持。 |

S02 索引 961，S03 索引 975 個 o200k_base tokens（含 Markdown）。對比以規格內不透明色對計算。地域 CJK、真機、跨瀏覽器、讀屏、完整互動和 WCAG 符合性仍待驗證。未繞過安全檢查。可送交 High 審查，需以所列缺口判斷是否補充 Revolut 實質畫面。

Phase 3C.1 修正、數學檢查及仍待驗項目見 [修正報告](REMEDIATION_REPORT.md)。
