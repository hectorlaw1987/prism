# 路線圖

| 階段 | 狀態與交付 |
|---|---|
| Phase 1 | 保存 30 筆美學評分與核准方向。 |
| Phase 3A／3A.1 | 共用資料敘事研究與獨立查核完成。見 [歷史驗收限制](research/phase-3a/INDEPENDENT_AUDIT.md)。 |
| CP01 | 本機標籤 prism-v0.1.0。 |
| Phase 3B／3B.1 | S01 研究規格與共用 token 架構完成。CSS、互動覆蓋與再散布權仍為 PARTIAL。 |
| CP02 | 本機標籤 prism-v0.2.0，指向已核准的 3B／3B.1 提交。 |
| Phase 3C | S02 Modern Premium、S03 Bold Fintech 研究、交叉比較及獨立 High 審查已完成。Phase 3C.1 修正與規格獲核准納入 CP03，保留原驗收限制。 |
| Phase 3D | S04 Intelligent Editorial、S05 Strategic Intelligence 研究、獨立 High 審查及 Phase 3D.1 修正已完成，規格獲核准納入 CP04。 |
| Phase 3E | S06 Visual Intelligence、S07 Cinematic Impact 研究、獨立 High 審查及 3E.1 修正完成。CP05 已獲核准，七個風格的個別研究規格全部驗收。 |
| CP06 | Phase 3F.1 共用 token 架構已驗收。Phase 3F.1.1 四項授權移轉完成，現行嚴格驗證及 52 個負向回歸案例通過。 |
| CP07 | 共用元件契約、11 格 Input 移轉及靜態驗收完成。獨立 Phase 3F 規格工作結束。 |

## Phase 4–6

| 階段 | 交付 |
|---|---|
| Phase 4 — Functional MVP | 落實最低財務資料完整性及簡報版面規則，建立可重用 HTML 元件與首批可運作簡報。初始採用 S01、S02、S06。在實作時驗證操作、輔具及渲染。 |
| Phase 5 — Real-world Benchmark | 對照 PRISM 與直接由 AI 產生的 HTML，納入擁有人視覺評估，改善實際輸出品質，依證據擴充其他風格。 |
| Phase 6 — Skill Packaging | 封裝可重用 Codex Skill，提供漸進式上下文載入、實用自動驗證及使用文件。 |

## 延後需求

- Phase 4 依首批案例選取最小財務資料規格，保留口徑、單位、原值、缺值、零、不確定性及關鍵限定。
- Phase 4 按安全區、語系、字形、標題長度與分頁決定實際版面和 S01 投影片字級，以核准的 `DESIGN_RANGE` 為輸入。
- 依 MVP 與實際比較擴充語系、風格和測試。真實宿主、焦點、鍵盤、觸控、讀屏及靜態等價納入執行時驗證。按需載入和廣泛自動化隨 Phase 6 封裝。
