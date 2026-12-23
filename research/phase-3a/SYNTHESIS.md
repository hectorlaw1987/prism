# Phase 3A 研究總結

資料敘事規格共用於 S01–S07，採用相同的資料定義、證據與無障礙契約。事件、時間、地理或分布可用不同標記表現；視覺風格、排版、動畫與呈現模式各自可換。

| 來源 | 主要發現 | 建議採納 |
|---|---|---|
| [DS01 Our World in Data](DS01-OWID/CASE_STUDIES.md) | 三個研究圖表把軸、單位、選擇、定義與方法放於同一閱讀路徑。行動縮減常設控制欄。 | 可重用 ChartFrame、來源與方法卡、視圖和時間共用狀態。 |
| [DS02 The Pudding](DS02-PUDDING/CASE_STUDIES.md) | 三個案例分別以逐步模擬、空間探索與過程／成品對照推進。AI 實驗在孤立原型較容易成功，資料邊界、連結與複雜回歸需人備查。 | 使用資料可驗證的分鏡、雙向步驟控制、靜態圖說、人工校驗。 |
| [DS03 Information is Beautiful](DS03-IIB/CASE_STUDIES.md) | 氣泡、矩形與環形矩陣分別把事件、量級與質性關聯壓縮成可掃讀的圖。行動標籤、面積比較和類別色需要可查的文字。 | 以一個比較問題選擇編碼，提供資料表、類別圖例、有效篩選和授權標註。 |

## 共用規格原則

- 讓問題決定圖型。趨勢用時間位置，精確排名用共軸位置或長度，概念對應才應優先考慮類別矩陣。
- 將單位、分母、期間、基線、來源與資料狀態保留至圖、表、匯出及每種呈現模式。移動版可調整密度，保持圖意、比較口徑及查核途徑。
- 用狀態或分鏡保存互動。為每個模式提供前進、返回、資訊等價途徑與有限的動態。
- 明示模型、估計、實績、示意和預測的差異。對生成式稿件逐一核對原值、來源存在、邊界條件與異常。
- 選擇最小組件以交付目前需要的互動，依真實的資料規模、裝置與輸出需求審查依賴。

## 候選可重用元件

| 元件 | 建議可編輯欄位 | 需保留的等價途徑 |
|---|---|---|
| ChartFrame | title、metric、unit、timeRange、series、layout | 靜態圖、描述、資料表 |
| SourceDisclosure | publisher、snapshot、method、license、knownLimitations | 簡潔來源與可完整展開註記 |
| EntitySelector / TimeRange | labels、selectedEntities、min/max、default、reset | 可讀搜尋及鍵盤操作 |
| ScenarioPanel | baseline、assumptions、inputs、run、outcomes | 基線表、文字情境、資料狀態 |
| StoryStep | heading、evidenceRef、changes、annotation、fallback | 前後按鈕、跳步和無動畫 |
| AnnotationList / Tooltip | entityKey、timeKey、value、unit、interpretation | 文字清單及按鍵可開啟的圖中註記 |
| DataTable | rowKey、columnSchema、sort、missingStatus、numericFormat | 結構化讀取、精確值與可查來源 |
| GraphicLegend | encoding、categories、thresholds、color/pattern | 色名、標籤、線型及數值範圍 |

最小實作路徑按模式決定。原生 HTML、SVG 和精簡 JS 能涵蓋多數研究圖和報告。規模、動態、地理與多種繪圖帶來測試和分發需求時，再考慮專用模組。 [技術比較](../../design-system/data-storytelling/IMPLEMENTATION_NOTES.md)。

[選案](CASE_SELECTION.md) · [證據與來源](SOURCE_REGISTRY.md) · [規則](../../design-system/data-storytelling/DESIGN_RULES.md) · [驗收](AUDIT_REPORT.md)。
