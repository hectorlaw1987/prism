# 十個共用元件家族

各家族套用 [槽位型別](SLOT_TYPES.md)、[宿主規格](HOST_SURFACE_CONTRACT.md)、[無障礙契約](ACCESSIBILITY_CONTRACT.md) 及 [別名限制](ALIAS_RESOLUTION.md)。表中原生狀態取自 CP07 來源。狀態適用性依實例及能力而定。存在綁定代表來源有值，元件行為及組合規則屬契約提案。

| 家族與來源鍵 | 原生狀態 | 必需／條件／選用槽 | 操作與省略規則 |
|---|---|---|---|
| `primaryButton.*` | default、hover、active、focusVisible、disabled | fg、bg。焦點時 focus。 | 具名按鈕執行主要動作，用填面形成外界與非色彩按壓回饋。停用時封鎖激活並保留必要說明。 |
| `secondaryButton.*` | default、hover、active、focusVisible、disabled | fg、bg。啟用時 border，焦點時 focus。 | 次要動作，具名且支援鍵盤。停用外框可省略，停用綁定可重用主按鈕。 |
| `link` ← `textLink.*` | default、hover、active、focusVisible | fg、bg。焦點時 focus。 | 具可理解目的的導覽連結。既有預設為常態單線、hover 加粗、active 雙線。共用要求是提供可辨識的非色彩線索。目標不可用時顯示原因文字，省略連結操作。 |
| `card.default` | default | fg、bg。裝飾 separator 選用。 | 由標題、內容與間距分組。卡片內具名連結及按鈕各自承擔互動與焦點。 |
| `input.*` | default、hover、active、focusVisible、disabled、error、errorFocusVisible | fg、bg。啟用時 border，焦點時 focus，有提示時 hint。錯誤時 border、marker、messageFg，messageBg 選用。 | 持續可見的欄名、輸入值、提示和修正說明。唯讀保留查閱及對比。停用欄位如含必要值或原因，旁邊另提供可閱讀等價資訊。 |
| `tab.*` | default、hover、active、focusVisible、selected、disabled | fg、bg。啟用時 border，焦點時 focus，選取時 marker。 | tablist／tab／tabpanel 關聯。已選有非色彩標記及程式化狀態，底線為既有視覺預設，停用略過激活，當前面板仍可閱讀。 |
| `badge.*` | default、positive、warning、negative、information | fg、bg。 | 以可讀文字呈現狀態，可加同意義符號。需要操作時用獨立控制元件。 |
| `tooltip.default` | default（能力啟用時） | fg、bg、border 均為必需。 | 描述觸發器的短提示，具鍵盤、指標及觸控等價路徑。任一必要槽或宿主失效時停用整組能力，保留可見詳情。 |
| `dataTable.*` | default、hover、selected、focusVisible | fg、bg。選取時 marker，焦點時 focus。default 的裝飾 separator 選用。 | 靜態以語意表格閱讀。只有具備相應操作的列或控制才有互動狀態。 |
| `chartContainer.default` | default | fg、bg。具意義基準時 marker，裝飾 grid 選用。 | 提供圖名、單位、範圍、來源及等價資料。互動由具名控制承擔，附於圖中的資料標記有可鍵盤及靜態查閱途徑。 |

逐家族、狀態、主題與宿主的精確來源可從 [逐筆盤點](../../research/phase-3f/COMPONENT_INVENTORY.json) 中的 `styles.<ID>.bindings` 查到。每筆原生記錄附 DESIGN_TOKENS.json、COMPONENT_PATTERNS.md 及 COLOR_PAIRING.md 對照。機器契約的允許槽、語意角色與原始鍵見 [COMPONENT_SCHEMA.json](COMPONENT_SCHEMA.json)。

## Input 的最低有效契約

`fg/bg` 是 REQUIRED_FOR_COMPONENT。啟用欄位的 `border`、鍵盤焦點的 `focus`、有一般提示時的 `hint`、有錯誤時的 `border/marker/messageFg` 屬 REQUIRED_WHEN_STATE_ACTIVE。當沒有獨立的 `messageBg`，將訊息和圖示放在已核准且與前景配對的 `color.surface.primary`。背景屬 OPTIONAL_VISUAL。

持續標籤、可見且指向修正的錯誤文字、`aria-invalid="true"` 和 `aria-describedby` 指向已存在的錯誤文字節點屬 REQUIRED_ACCESSIBILITY_SEMANTIC。一般提示若仍適用，保留其描述 ID。有必要時在錯誤或停用狀態用已核准外區承載持續提示。圖示可輔助辨識錯誤，其語意由同區的文字承載。S01–S03 的精確來源移轉見 [移轉計畫](MIGRATION_PLAN.md)。

## Data table

以列／欄標題與資料格建立關聯。複雜表頭使用可解析的 ID 關聯。保留列名稱、欄名、單位、精度和標示缺值的文字。可比較數值依欄靠右或按小數位對齊，使用 tabular numerals（字體支援時），保留本地化格式。排序由可鍵盤操作的具名控制承擔，相關欄首揭露方向。選列以勾選、明確可見文字等非色彩標記，搭配角色相符的選取語意。已選列同時獲焦時保留選取填面、標記及內在表格關聯。窄版只讓表格區局部橫捲，提供可發現的溢出提示及鍵盤捲動，確保欄首與資料一一對應；靜態輸出可分段重複列欄標題並維持讀序。

## Chart container

圖內文字、註釋及具意義的參考標記使用已核准的圖表實底。圖名、單位、期間、基準及資料來源可循讀序取得。靜態圖框不加入無操作的 Tab 停點。互動圖的篩選、探索及重設各有具名鍵盤路徑，等價表格或文字在圖旁可直接取得，保留所有必要資料與限定。以直標、點形等保持系列身分，另用名稱、圖案或標記表達觀測／估計等資料狀態。S06 的折線線型只用於資料狀態，系列身分由直標、點形或分組保留。缺值保持缺值及原因，已知零保留數字和單位。區間及其他不確定性應可從圖例、區間值與靜態資料理解。參考值依資料意義決定，避免將裝飾格線用作必要基準。財務計算、圖型選擇和詳細金融語義留在Phase 4 的最小財務資料完整性規格及後續需求。
