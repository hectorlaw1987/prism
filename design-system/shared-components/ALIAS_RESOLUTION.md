# Alias 解析與限制

1. 依風格載入同一份 v2 元件 map，將規格家族 `link` 對回來源鍵 `textLink`。確認來源鍵的家族及狀態。
2. 由使用端追蹤 `componentRef` 到直接綁定。每步檢查目標存在、為同風格的有效元件鍵、且用邊界白名單核准。保留完整走訪鏈；再次造訪已在目前鏈上的鍵即回報循環。
3. 來源整組 alias 僅允許 `classification` 與 `componentRef`。需要增加或改變槽時，在獲准後將使用端實體化成直接綁定。複合狀態只允許契約所列的覆加槽，發生在整組資料解析之後。
4. 使用端仍按自己的家族和狀態檢查必需槽、語意角色、明暗以及相鄰宿主條件。錯誤、焦點與選取的無障礙語意取決於使用端的實際狀態。完整 tooltip 能力必須合併通過，S07 場景色與 S06 專色各遵守共用 token 的範圍。即使來源目標內的顏色可用，亦須驗使用端的角色限制。
5. 目標缺失、跨風格、循環、錯層、型別或用途錯誤一律回報。缺少選用槽時執行明列省略規則。必要槽只可用已核准、同風格且同主題的替代，否則停用能力或回報缺口。不得依相同色碼推斷替換。

| 白名單方向 | 來源數量 | 限制 |
|---|---:|---|
| `textLink.hover/active` → `textLink.default` | 14 | 顏色共用。單線、粗線、雙線使互動分明。 |
| `tab.default/hover/active/focusVisible` → 同狀態 `secondaryButton` | 28 | tab 保有 tablist、選取及 panel 關聯。 |
| `secondaryButton.disabled`、`tab.disabled`、`input.disabled` → `primaryButton.disabled` | 21 | 只共享停用色組。必要文字、提示與原因按使用端規則保留。 |
| CP06 過渡限定，`input.hover/active/focusVisible` → 同狀態 `secondaryButton` | 9 | CP07 已實體化這九筆，保留原參照並補齊提示槽。 |

CP06 的 72 個及 CP07 的 63 個整組別名均為單跳。解析器每一跳都檢查白名單，並拒絕循環。九筆 Input 移轉逐筆列於 [移轉登錄](../../research/phase-3f/COMPONENT_MIGRATION_REGISTER.md)。完整來源、指標及展開槽在 [盤點](../../research/phase-3f/COMPONENT_AUDIT.md)。
