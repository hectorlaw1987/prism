# 元件、狀態與契約

**PROPOSED**。以下為 PRISM 研究規格。

| 元件 | 已定義狀態 |
|---|---|
| primaryButton | default、hover、active、focusVisible、disabled |
| secondaryButton | default、hover、active、focusVisible、disabled |
| textLink | default、hover、active、focusVisible |
| card | default |
| input | default、hover、active、focusVisible、disabled、error、errorFocusVisible |
| tab | default、hover、active、focusVisible、disabled、selected |
| badge | default、positive、warning、negative、information |
| tooltip | default |
| dataTable | default、hover、selected、focusVisible |
| chartContainer | default |

一般連結單線、hover 粗線、active 雙線，三態共用前後景並保留外環。按鈕以填面和輪廓回饋；按壓另有內線或位移的靜態替代，停用保留語意與原因。核准按鈕外背景見配色表。Tab 已選以底線及 aria-selected，表列已選以勾選及語意狀態；排序寫出方向，資料表提供表頭與標題。選取和焦點疊加，外環留間隙。欄位名稱持續可見，錯誤狀態保留邊框與圖示，以 aria-invalid 與欄位關聯的可見文字指明修正；錯誤焦點兩者同存。輸入提示與錯誤文字可同時出現，後者使用獨立訊息槽；一般提示若繼續顯示，放在表中核准的宿主並使用次文字色。連結懸停與按壓共用預設配對，次按鈕停用與頁籤停用共用主按鈕停用綁定。messageFg、messageBg 沿用 3C.1 可選槽。提示提供鍵盤、指標與觸控等價途徑、可關閉，必要資料在正文或表內。圖框標籤與來源均在實底。

矩陣採 dataTable 與 tab 概念，另有文件層的準則、權重、條件和責任人，尚未擴張通用元件槽。

[色彩配對表](COLOR_PAIRING.md)

**複合狀態**。tab 或 dataTable 列同時 selected 和 focusVisible 時，先解析 selected（含別名），保留其 `fg`、`bg`、`marker` 及已定義的 `border`，再只合併 focusVisible 的 `focus`。選取期間 `fg/bg/marker/border` 以 selected 為優先；表列沒有 selected 邊界槽，沿用既有容器邊界，維持勾選。禁止整組套用 focusVisible 覆寫選取。Tab 保留可見底線和 `aria-selected="true"`；可選列保留勾選和其角色適用的選取語意（如 grid 的 row 使用 aria-selected，原生表格可用列內具名核取方塊及其 checked 狀態）。外環位於元件外側，與邊界或標記留間隙；環兩邊均須為同一核准的不透明宿主（background.primary、surface.primary 或 surface.elevated）。核對外環對宿主、選取標記與適用邊界對填面，以及文字對選取填面。兩種狀態的驗收須可同時辨認焦點和選取。若外環跨越混合背景，須先調整宿主或另做合成驗證。

`input.errorFocusVisible` 已為完整綁定。相對 `input.error` 只增加 `focus`，錯誤文字、圖示、邊界、訊息底與 `aria-invalid` 均保留。錯誤的外框及 tooltip 外框限三種已列宿主。錯誤圖示和文字使用實底，焦點環沿用上述間隙契約。
