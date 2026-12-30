# 槽位型別與需求分類

各視覺槽接受本風格的 `{"ref":"color.…"}`，明暗各解析到 CP06 驗收的共用 token 目錄所定義的 COLOR。代碼固定使用英文識別碼。語意角色限制比 COLOR 型別更精確，具體白名單由 [COMPONENT_SCHEMA.json](COMPONENT_SCHEMA.json) 的家族狀態定義列出。

| 槽 | 型別 | 驗證 |
|---|---|---|
| fg | TEXT_COLOR | 控件、標籤或內容的語意前景，對實際底色驗文字。 |
| bg | OPAQUE_SURFACE_COLOR | 內容緊鄰的同主題不透明實底。 |
| border | BOUNDARY_COLOR | 控件或錯誤邊界，驗內外相鄰面。 |
| marker | SEMANTIC_MARK_COLOR | 以正確用途的色角表示選取、錯誤或圖表基準，帶非色彩線索。 |
| focus | FOCUS_COLOR | `color.focus.indicator`。寬度用 `border.focus` 的有效正值，保留間隙與可見區。 |
| hint | TEXT_COLOR | `color.text.secondary`，對提示文字自己的宿主驗算。 |
| messageFg | ERROR_TEXT_COLOR | `color.semantic.negative` 錯誤訊息前景。 |
| messageBg | OPAQUE_SURFACE_COLOR | 可顯式提供核准實底。省略時要求同等核准的不透明宿主。 |
| grid | DECORATIVE_LINE_COLOR | 圖框裝飾格線。需承載意義時採參考標記契約。 |
| separator | DECORATIVE_LINE_COLOR | 分組的裝飾分隔。需要靠邊界辨識操作時使用 border 契約。 |

| 分類 | 條件 |
|---|---|
| REQUIRED_FOR_COMPONENT | 家族存在時必要的前景和背景。 |
| REQUIRED_WHEN_STATE_ACTIVE | 啟用對應狀態或能力時必要的 focus、marker、border、messageFg 或 hint。沒有提示內容時可省略 hint。Tooltip 啟用時其 border 必需。 |
| OPTIONAL_VISUAL | 符合宿主和語意即可提供。省略圖表裝飾、卡片分隔或獨立訊息底時仍保留結構與必要資訊。 |
| REQUIRED_ACCESSIBILITY_SEMANTIC | 名稱、操作、可見與程式化狀態、欄位和描述關聯、資料表關聯及靜態等價資料等，依適用情境提供。 |

停用來源共用 fg、bg，必要原因與值以核准文字配對顯示。條件槽在相容性矩陣仍標示其條件性，錯誤／停用狀態的外部提示由已核准的 `input.default.hint` 語意及外置 `surface.primary` 承載。明暗成組載入，禁止從另一主題、另一風格或偶然相同的色碼補值。
