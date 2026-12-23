# 互動規格

所有模式皆為 **PROPOSED**。顯示由資料、選取、時間與情境的明確狀態驅動。更新圖、圖例、說明與表格應為同一次變更。

| ID | 模式與狀態 | 輸入、回饋與離開 | 靜態與行動替代 | 依據 |
|---|---|---|---|---|
| IP01 | Tooltip：idle → preview → pinned → idle | hover、鍵盤焦點或點按可取得同一詳情；需要固定時加 tap/Enter，浮層可由 Escape 或具名關閉鈕關閉。內容隨資料提供點名、值、單位、日期與狀態。 | 邊緣翻轉位置，觸控以底部明細或有標籤的並列資訊。 | DS03-C01-D；DS-INT-001 |
| IP02 | Series toggle：default → selection → reset | 顯示已選和動作後結果，切換有可讀狀態，空集合呈現明確提示。 | 窄版用展開或原生選單；備援表格同序。 | DS01-C01-D；DS-INT-002 |
| IP03 | Time range：valid → input → commit 或 invalid | 年份輸入、箭頭、拖曳、重設等價。越界提示保留上個有效值。播放可暫停。 | 兩個有名稱的數字欄及增減按鈕。 | DS01-C02-D；DS-INT-003 |
| IP04 | Scenario：base → draft → running → result/error → reset | 明示參數和範圍、更新狀態、基線和偏差。費時運算可取消，避免舊結果覆蓋後一次輸入。 | 保留參數表、代表情境與輸出摘要。 | DS02-C01-S；DS-INT-004 |
| IP05 | **EXPERIMENTAL** Scroll step：intro → step n ↔ step n+1 → exit | 以步驟 ID 驅動固定圖區，返回立即回復正確狀態。提供上一步、下一步及跳過。 | 小視窗按正常流排圖；減少動態只切換終態。 | DS02-C01-S；DS-INT-005 |
| IP06 | Disclosure：collapsed ↔ expanded | 原生 details 或帶 aria-expanded 的按鈕，展開方法／材料，控制項保持可見。不可略去基礎語意。 | 文字版可預設展開並列目錄。 | DS01-C01-AFTER；DS-INT-006 |
| IP07 | Annotation：hidden → preview ↔ selected → closed | 可用焦點、點擊或清單定位資料點。關閉回原控制項；換圖後應依資料鍵重新定位或標示不適用。 | 圖下按時間或類別順序排註記。 | DS01-C01-S；DS-INT-007 |

共通驗證包括無滑鼠、觸控單點、快速連擊、重設、缺值與禁用 JavaScript 的閱讀。狀態更新摘要以適度的 live region 告知，避免逐幀朗讀。
