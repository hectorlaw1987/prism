# 狀態組合

## 決定順序

1. 以元件家族及啟用能力篩選適用的狀態旗標。從單一風格選定主題，展開各候選的整組別名。
2. 停用優先封鎖 hover、按壓和激活回饋。必要的選取、有效錯誤、名稱、資料與不可用原因以角色相符的狀態、標記及可讀文字保留。原生 disabled 控件依原生焦點規則，靜態組合拒絕附加焦點。出於可發現性而保留在焦點序的 `aria-disabled` 控件仍須顯示獨立焦點，且阻擋鍵盤及指標激活。
3. 在可操作項中，同時有 active 和 hover 時使用 active 的瞬時回饋。selected 和 error 是家族限定的持續狀態。對已選項，瞬時回饋只加核准的非色彩線索。input 有效錯誤優先於一般 hover／active，保留錯誤色組、標記、訊息和描述關聯。其餘採 active → hover → default。
4. `focusVisible` 疊加獨立 focus 槽及幾何規格。它的原生綁定描述 default 聚焦的來源色組，疊加時只擷取 focus，保留底層的其它槽、標記與語意。外環與控件／錯誤外框留隙，使用同一已核准宿主色。
5. 合成後驗必需槽、對比、相鄰宿主和可及語意。以狀態集合比對，輸入順序不影響結果。未支援的家族或旗標組合回報具名錯誤。徽章的資料狀態由資料決定，與指標交互排序無關。

| 適用的組合 | 家族 | 槽及語意 |
|---|---|---|
| selected + focusVisible | tab、dataTable | 選取 fg、bg、marker、適用 border 全保留，只加 focus。保留非色彩選取及程式化狀態。 |
| hover + selected | tab、dataTable | 保留選取槽，另用不遮蔽標記的線型或獨立輪廓，在必要時驗 3:1。 |
| active + selected | tab | 保留選取槽，另用按壓內線等不依賴動態的回饋，在必要時驗 3:1。 |
| error + focusVisible | input | 錯誤 fg/bg、border、marker、可見錯誤文字、messageFg、已提供的 messageBg 與 hint 皆保留。只加 focus，且保留 aria-invalid 與錯誤描述關聯。 |

有多於兩個旗標時仍用上列順序。例如 tab 同時 selected、hover、active、focusVisible 時，由 selected 供色組，active 供按壓線索，focus 供外環。互動線索如因宿主、減少動態或版型必須替換，替代線索須保留同一含義。dataTable 沒有原生 active 視覺狀態，按鈕和核取方塊各自處理按壓。既有 `input.errorFocusVisible` 要與組合後的錯誤受保護槽及焦點相符。

CP07 具有 42 個可從來源靜態組合的風格／家族格。矩陣沿用四種組合的對比覆蓋口徑。hover／active 與 selected 的非色彩回饋，以及多旗標的相鄰幾何仍待實作驗收。
