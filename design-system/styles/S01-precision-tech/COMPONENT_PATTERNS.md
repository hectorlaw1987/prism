# 元件與深度

| 元件 | S01 建議 | 檢查 |
|---|---|---|
| 按鈕、導覽 | 同一操作區以一個主動作為預設，其餘用描邊或文字；報告導覽採章節及目前位置。 | focus、hover、disabled 與 touch 有區分。 |
| 卡片、功能分段 | 以一層底色差加細框容納同一任務，內嵌材質只再加一層。 | 去掉陰影仍能看見區域邊界。 |
| 度量、徽章 | 數值、單位及資料狀態做語意分組，徽章寫明真正狀態。 | 以灰階檢查狀態及負值。 |
| 分頁、比較 | 標籤共軸，提供 active 文字或底線，切換後維持脈絡。 | 窄版使用按鈕或文字，驗鍵盤路徑。 |
| 表格、圖表 | 可讀表頭、固定小數精度、別用產品畫面代替資料。 | 抽查值及來源、窄版局部捲動。 |
| Showcase、Callout | 優先演示一個真實任務；靜態有步驟與結論，關注內容前景。 | 禁用動畫後仍可讀。 |

陰影主要留給浮層，常設表面以邊框或色階分離。格紋限制於外圍空間，漸層光放在圖表外並遠離標籤。

## 狀態配置

每列使用 DESIGN_TOKENS.json 的同名元件。狀態鍵如 `primaryButton.focusVisible`，同色的狀態仍各有操作語意。共用 12 組完全相同的綁定。焦點環只覆加在當前狀態上，保留 selected 標記和當前前景／背景；互動優先序為停用、按壓、已選、懸停、預設，焦點獨立。停用例外只用於實際無法操作的控件。

| 元件 ID | 適用狀態 | 非色彩判讀及例外 |
|---|---|---|
| primaryButton、secondaryButton | default、hover、active、focusVisible、disabled | 懸停可用底線或輪廓，按壓用內框，鍵盤用外環。使用原生停用或等價語意，必要時另顯示不可用原因。 |
| textLink | default、hover、active、focusVisible | 常態有底線，懸停改粗，按壓可加雙線。無通用停用連結；不可用時以說明文字取代連結。 |
| card | default | 標題與間距分辨群組。可操作卡由內部連結或按鈕提供完整狀態。 |
| input | default、hover、active、focusVisible、disabled | 標籤持續顯示，按壓用內框，焦點用外環。只讀另列文字狀態；若有錯誤，使用文字與警示圖示。 |
| tab | default、hover、active、focusVisible、selected、disabled | 已選有底線和可讀狀態；擁有焦點的已選項保留底線。 |
| badge | default、positive、warning、negative、information | 使用狀態文字或帶說明的符號；非互動。 |
| tooltip | default | 提供可關閉浮層和等價詳情。必要內容持續可取得，內部控件遵守各自狀態。 |
| dataTable | default、hover、selected、focusVisible | 已選列有文字或選取標記，排序使用方向圖示及表頭狀態。無列選取時只呈現閱讀狀態。 |
| chartContainer | default | 附可讀標籤、資料來源與等價資訊，內部控制使用相應元件。裝飾格線和必要基準線各有獨立槽位。 |

[可用色彩配對](COLOR_PAIRING.md) · [token JSON](DESIGN_TOKENS.json)。
