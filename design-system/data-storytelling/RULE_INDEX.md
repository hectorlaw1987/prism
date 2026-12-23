# 資料敘事規則索引

優先級僅於觸發時適用，依[裁決順序](../../governance/RULE_PRECEDENCE.md)處理衝突。點選 ID 閱讀全文。

| 規則 | 級別 | 任務 | 觸發 | 指令 |
|---|---|---|---|---|
| [DS-VIS-001](DESIGN_RULES.md#ds-vis-001) | SHOULD | 比較 | 同量同口徑 | 共用尺度與基準 |
| [DS-VIS-002](DESIGN_RULES.md#ds-vis-002) | MAY | 概念圖 | 需找視覺隱喻 | 先寫判讀問題 |
| [DS-VIS-003](DESIGN_RULES.md#ds-vis-003) | SHOULD | 圖表 | 資訊密集 | 凸顯單一讀圖入口 |
| [DS-VIS-004](DESIGN_RULES.md#ds-vis-004) | SHOULD | 雙欄 | 窄版難讀 | 重排並保留比較 |
| [DS-VIS-005](DESIGN_RULES.md#ds-vis-005) | SHOULD | 圖卡 | 主圖附方法 | 並置摘要與來源入口 |
| [DS-NAR-001](DESIGN_RULES.md#ds-nar-001) | SHOULD | 報告 | 讀者需先定向 | 先交代問題或結論 |
| [DS-NAR-002](DESIGN_RULES.md#ds-nar-002) | MAY | 文章 | 單例能解釋機制 | 由單例展至整體 |
| [DS-NAR-003](DESIGN_RULES.md#ds-nar-003) | MUST | 分析 | 比較差異且談原因 | 分開基線、差異與因果 |
| [DS-NAR-004](DESIGN_RULES.md#ds-nar-004) | MAY | 審查 | 需比較過程與成品 | 提供雙向對照 |
| [DS-NAR-005](DESIGN_RULES.md#ds-nar-005) | SHOULD | 情境 | 結果取決於假設 | 比較基準與敏感度 |
| [DS-NAR-006](DESIGN_RULES.md#ds-nar-006) | SHOULD | 探索 | 證據弱或相反 | 重審、改題或停止 |
| [DS-ENC-001](DESIGN_RULES.md#ds-enc-001) | MUST | 面積圖 | 面積表示數值 | 面積與值成正比 |
| [DS-ENC-002](DESIGN_RULES.md#ds-enc-002) | MUST | 時間圖 | 距離表示經過時間 | 使用連續時間刻度 |
| [DS-ENC-003](DESIGN_RULES.md#ds-enc-003) | MUST | 地圖 | 以區塊填色比較 | 用可比的率及圖例 |
| [DS-ENC-004](DESIGN_RULES.md#ds-enc-004) | MUST | 面積圖 | 宣稱部分與整體 | 驗證可加總與口徑 |
| [DS-ENC-005](DESIGN_RULES.md#ds-enc-005) | MUST | 散佈圖 | 兩軸及可能有第三編碼 | 標定義、尺度和單位 |
| [DS-ENC-006](DESIGN_RULES.md#ds-enc-006) | SHOULD | 類別圖 | 色彩對應類別或概念 | 建立色義對照 |
| [DS-INT-001](DESIGN_RULES.md#ds-int-001) | SHOULD | 工具提示 | 精確值藏於點位 | 提供焦點與點按等價 |
| [DS-INT-002](DESIGN_RULES.md#ds-int-002) | SHOULD | 篩選 | 可選或切換序列 | 維持狀態及同步圖表 |
| [DS-INT-003](DESIGN_RULES.md#ds-int-003) | SHOULD | 時間控制 | 能以拖曳改期 | 提供非拖曳等價輸入 |
| [DS-INT-004](DESIGN_RULES.md#ds-int-004) | SHOULD | 模擬 | 參數可修改 | 顯示基線並可重設 |
| [DS-INT-005](DESIGN_RULES.md#ds-int-005) | EXPERIMENTAL | 捲動報告 | 同圖隨步驟變化 | 以可逆語意步驅動 |
| [DS-INT-006](DESIGN_RULES.md#ds-int-006) | SHOULD | 揭露 | 短文後附次要方法 | 標明開關並保留必讀資訊 |
| [DS-INT-007](DESIGN_RULES.md#ds-int-007) | MAY | 註記 | 需連接事件與資料點 | 以穩定資料鍵對齊 |
| [DS-DAT-001](DESIGN_RULES.md#ds-dat-001) | MUST | 所有量圖 | 顯示量或換算 | 標單位及相關口徑 |
| [DS-DAT-002](DESIGN_RULES.md#ds-dat-002) | MUST | 資料圖 | 存在缺失或抑制 | 區分零與缺值狀態 |
| [DS-DAT-003](DESIGN_RULES.md#ds-dat-003) | MUST | 實績與模型 | 混合資料狀態 | 區分實績、估計、預測及示意 |
| [DS-DAT-004](DESIGN_RULES.md#ds-dat-004) | MUST | 發布圖 | 聲稱須可追溯 | 列來源版本與變換 |
| [DS-DAT-005](DESIGN_RULES.md#ds-dat-005) | MUST | 多視圖 | 同一數值重複呈現 | 共用原值與口徑 |
| [DS-DAT-006](DESIGN_RULES.md#ds-dat-006) | MUST | 刻度圖 | 長度或尺度可能誤讀 | 長度用零線，轉換須標明 |
| [DS-DAT-007](DESIGN_RULES.md#ds-dat-007) | MUST | 模型圖 | 有誤差或估計狀態 | 有區間即標明，未知須揭示 |
| [DS-DAT-008](DESIGN_RULES.md#ds-dat-008) | MUST | 生成稿 | 要採納生成的聲稱 | 人工驗證數字、連結與編碼 |
| [DS-A11Y-001](DESIGN_RULES.md#ds-a11y-001) | MUST | 互動圖 | 停用操作會失去資訊 | 提供可獨立讀取等價內容 |
| [DS-A11Y-002](DESIGN_RULES.md#ds-a11y-002) | MUST | 視覺圖表 | 色彩承載必要訊息 | 加非色彩線索 |
| [DS-A11Y-003](DESIGN_RULES.md#ds-a11y-003) | MUST | 動態 | 使用非必要動態 | 可降低動態且保持終態 |
| [DS-A11Y-004](DESIGN_RULES.md#ds-a11y-004) | MUST | 互動 | 有需操作的功能 | 鍵盤可操作、可退出 |
| [DS-A11Y-005](DESIGN_RULES.md#ds-a11y-005) | MUST | 密集圖 | 窄視窗或放大 | 重排周邊並補等價詳情 |
