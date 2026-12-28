# 元件與狀態

採 [token JSON](DESIGN_TOKENS.json) 內的十種元件及 39 組狀態綁定，兼容共享欄位。外框與材質影像不干擾文字，按鈕及推論標題保留節制的色彩。

| 元件 | 狀態與非色彩線索 |
|---|---|
| primaryButton、secondaryButton | default、hover、active、focusVisible、disabled。回饋用輪廓或文字，停用以語意及原因說明。 |
| textLink | default、hover、active、focusVisible。default、hover、active 共用色對。常態單底線，hover 加粗底線，active 改雙底線。focusVisible 保留當前底線，另加外側焦點環。 |
| card | default。標題與邊界分組，內部互動由連結或按鈕承載。 |
| input | default、hover、active、focusVisible、error、errorFocusVisible、disabled。欄名持續顯示，錯誤狀態保留錯誤提示與圖示。 |
| tab | default、hover、active、focusVisible、selected、disabled。已選用底線及語意狀態，焦點與選取可並存。 |
| badge | default、positive、warning、negative、information。狀態有文字。 |
| tooltip | default。用已核准不透明表面，提供鍵盤、觸控或直接詳情與關閉動作。 |
| dataTable | default、hover、selected、focusVisible。排序方向、欄名、選擇狀態各有文字或結構。 |
| chartContainer | default。實底、可讀標尺、來源，弱裝飾線和必要基準線分離。 |

交互優先序為停用、按壓、已選、懸停、預設。focusVisible 疊加於當前狀態而不丟失既有標記。驗證與批准配對見 [色彩矩陣](COLOR_PAIRING.md)。

### 輸入錯誤與焦點

- `input.error` 以 `text.primary / surface.primary` 顯示輸入值。邊框 `border`、圖示 `marker` 與錯誤訊息 `messageFg` 指向 `color.semantic.negative`。訊息置於不透明 `messageBg`（`color.surface.primary`），加可見的「錯誤」及能指引修正的文字，圖示僅作輔助。
- `input.errorFocusVisible` 保留錯誤邊框、文字與圖示，以 `color.focus.indicator` 加獨立的外側焦點環。焦點環內外各與同一宿主背景相鄰，以間隙與錯誤邊框分開。宿主及對比條件見 [配色矩陣](COLOR_PAIRING.md)。
- 錯誤有效時設定 `aria-invalid="true"`，並用 `aria-describedby` 關聯欄位與錯誤訊息；保留原欄名及提示關聯。修正後撤下過期錯誤及其關聯。避免用純色或焦點位置傳遞錯誤。欄位、圖示、訊息及焦點均待可運行時逐項驗證。

`fg`、`bg`、`border`、`marker`、`focus` 為既有槽。 `messageFg`、`messageBg` 是 S02／S03 錯誤狀態的可選槽；共用元件可依槽位可用性，在 S01 使用原本盤點過的狀態。沒有變更全域 schema。
