# S03 可採納研究規則

全部是 **PROPOSED**。源案為類比或第一方說明，非 PRISM 驗收。財務數值與操作底線依 [共享規則](../../data-storytelling/RULE_INDEX.md)；MUST 僅限觸發後必要的正確性。

<a id="s03-001"></a>

### S03-001　主數字緊鄰單位

- 目的與優先級｜避免錯幣。MUST。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C02-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c02-d)。
- 證據界線｜OBSERVED：試算卡在數值旁標示貨幣。PROPOSED：PRISM 的單位位置及窄版折行。
- 適用與禁忌｜跨幣或度量卡。單位較長可折至下一行。
- 驗證｜窄版首讀找得到幣別。

<a id="s03-002"></a>

### S03-002　保留輸入與結果的視覺連接

- 目的與優先級｜讓因果可讀。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C02-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c02-d)。
- 證據界線｜OBSERVED：試算欄與結果在同區。PROPOSED：更新後的狀態保留與關聯；這張圖未測重新計算。
- 適用與禁忌｜匯率試算。手機可垂直相鄰。
- 驗證｜變更金額後查到輸出。

<a id="s03-003"></a>

### S03-003　分開匯率與費用槽

- 目的與優先級｜讓成本可比較。MUST。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：比較列有費用、匯率與到帳數字的區別。PROPOSED：以獨立槽位維持相同口徑。
- 適用與禁忌｜換匯/交易前。總額另列。
- 驗證｜抽查費用及匯率各自帶口徑。

<a id="s03-004"></a>

### S03-004　比較卡以固定位置顯示限制

- 目的與優先級｜避免優勢遮住例外。SHOULD。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C03-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c03-s)。
- 證據界線｜DOCUMENTED：方案比較文字可辨識限制與例外。PROPOSED：比較卡固定顯示位置；原站定位、密度與視覺樣式 UNVERIFIED。
- 適用與禁忌｜方案頁。適用條件放同區。
- 驗證｜並排可定位兩方案限制。

<a id="s03-005"></a>

### S03-005　用醒目字而非醒目的風險色突出主值

- 目的與優先級｜避免品牌色換義。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C01-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c01-d)。
- 證據界線｜OBSERVED：Wise 首頁以字級及色塊建立重點。PROPOSED：資料風險與品牌色分離，首頁不驗證此編碼。
- 適用與禁忌｜財務摘要。紅綠已定義時另標。
- 驗證｜切灰階仍讀到風險。

<a id="s03-006"></a>

### S03-006　將初始金額標為示例

- 目的與優先級｜分開示例和交易。MUST。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C02-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c02-d)。
- 證據界線｜OBSERVED：試算畫面載有預填金額。PROPOSED：視資料性質明示 ILLUSTRATIVE；單張畫面不能判定金額的原站語意。
- 適用與禁忌｜公開試算。無數值時留空說明。
- 驗證｜按 DS-DAT-003 找出狀態。

<a id="s03-007"></a>

### S03-007　同一方案維持相同時間基準

- 目的與優先級｜避免月年錯讀。SHOULD。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C03-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c03-s)。
- 證據界線｜DOCUMENTED：方案條款有各自的費用與時間計算條件。PROPOSED：在同一比較槽顯示同口徑的時間基準。
- 適用與禁忌｜費用比較。跨期需換算及標記。
- 驗證｜抽查月價年價標籤。

<a id="s03-008"></a>

### S03-008　核對接受報價前的資訊區

- 目的與優先級｜讓操作後果可理解。SHOULD。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C02-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c02-s)。
- 證據界線｜DOCUMENTED：轉帳說明區分匯率、費用、時點及適用條件。PROPOSED：接受報價前集中呈現必要資訊；交易流程 UNVERIFIED。
- 適用與禁忌｜轉帳展示。純報告用摘要。
- 驗證｜能找到費用、到帳額及時點。

<a id="s03-009"></a>

### S03-009　費用與到帳額保持對齊

- 目的與優先級｜支援橫向掃讀。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：比較列把費用、匯率與到帳資訊分區。PROPOSED：窄版仍保持所屬欄位與作用。
- 適用與禁忌｜表格。長語系允許換行。
- 驗證｜放入長幣別仍有對齊。

<a id="s03-010"></a>

### S03-010　排序需顯示依據

- 目的與優先級｜解釋比較結果。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：靜態比較畫面顯示比較項目排列。是否有排序控制、切換結果、方向及回饋均 UNVERIFIED；明示排序依據是 PROPOSED。
- 適用與禁忌｜產品表。不可比較列明示。
- 驗證｜切換排序可讀方向與欄位。

<a id="s03-011"></a>

### S03-011　必要欄位不依賴提示

- 目的與優先級｜避免觸控失讀。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：部分費用及比較資訊在主畫面可見。工具提示與觸控替代未測；PRISM 的可直接讀取條件屬 PROPOSED。
- 適用與禁忌｜密集表。詳細說明可揭露。
- 驗證｜無懸停仍能判讀。

<a id="s03-012"></a>

### S03-012　把輸入錯誤貼到相關欄位

- 目的與優先級｜減少重試。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C02-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c02-d)。
- 證據界線｜OBSERVED：試算畫面包含金額等欄位。錯誤展示、焦點及宣告均 UNVERIFIED；就近顯示錯誤屬 PROPOSED。
- 適用與禁忌｜轉換試算。全局錯誤另列摘要。
- 驗證｜用無效數字驗焦點及文字。

<a id="s03-013"></a>

### S03-013　建立明確待更新狀態

- 目的與優先級｜阻止舊值誤用。SHOULD。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C02-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c02-s)。
- 證據界線｜DOCUMENTED：公開報價說明包含更新與確認條件。PROPOSED：待更新狀態與舊值處理；原站的 pending 樣式和行為 UNVERIFIED。
- 適用與禁忌｜非同步報價。可用時間註明。
- 驗證｜連續改兩次，舊值不偽裝新值。

<a id="s03-014"></a>

### S03-014　交易風險用文字共識

- 目的與優先級｜防止色彩獨占。MUST。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C01-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c01-s)。
- 證據界線｜DOCUMENTED：首頁文字可支持產品分流，沒有驗證風險標記或配色。PROPOSED：風險與狀態需文字及其他等價指標。
- 適用與禁忌｜金融狀態。品牌重點色保持獨立。
- 驗證｜灰階仍讀到狀態與範圍。

<a id="s03-015"></a>

### S03-015　大數不遮限定條件

- 目的與優先級｜維持1屏可信度。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C02-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c02-d)。
- 證據界線｜OBSERVED：截圖內主要金額位於控制區。PROPOSED：320 CSS px 下單位及判讀條件仍可讀取；尚未以這個尺寸驗證。
- 適用與禁忌｜行動數值卡。長值可用可還原短表示。
- 驗證｜320 px 檢查主要值、單位及限定。

<a id="s03-016"></a>

### S03-016　以多欄網格承載高密度

- 目的與優先級｜保持閱讀軸。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：桌面比較區並欄呈現。PROPOSED：以同一資料重排至窄視窗；沒有以靜態圖確認所有切換。
- 適用與禁忌｜桌面比較。手機堆疊且重列欄位。
- 驗證｜用三視窗核對值與欄標。

<a id="s03-017"></a>

### S03-017　圖與表共用排序和資料

- 目的與優先級｜避免兩種結論。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：靜態畫面的比較列同列展示資料。PROPOSED：用同筆資料對照圖、表及排序；圖表同步、排序互動均 UNVERIFIED。
- 適用與禁忌｜互動報告。載入時交代狀態。
- 驗證｜抽樣比對兩處同筆數值。

<a id="s03-018"></a>

### S03-018　主要行動使用一個高對比槽

- 目的與優先級｜清楚區分閱讀和動作。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C01-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c01-d)。
- 證據界線｜OBSERVED：Wise 首頁的主要按鈕區與周圍內容可視區別。PROPOSED：同任務單一主要槽位，不據圖判定 Tab 路徑。
- 適用與禁忌｜核對頁。靜態圖不模擬交易。
- 驗證｜Tab 可定位單一主要操作。

<a id="s03-019"></a>

### S03-019　以可重設基線呈現情境

- 目的與優先級｜避免失去比較口徑。SHOULD。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C02-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c02-s)。
- 證據界線｜DOCUMENTED：轉帳條件隨金額、匯款路徑等改變。PROPOSED：可重設的共同基線；原站重設是否存在或有效 UNVERIFIED。
- 適用與禁忌｜假設切換。文件結果須附輸入。
- 驗證｜重設還原假設與圖。

<a id="s03-020"></a>

### S03-020　高對比重點限於單一層級

- 目的與優先級｜避免全頁爭奪注意力。MAY。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C01-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c01-d)。
- 證據界線｜OBSERVED：首頁以主張及大字建立優先順序。PROPOSED：移植至 16:9 的單層重點，未驗投影。
- 適用與禁忌｜16:9。兩重點用並列語意。
- 驗證｜從投影距離找到起始值。

<a id="s03-021"></a>

### S03-021　明示實績、估計、預測及示意狀態

- 目的與優先級｜避免誤認承諾。MUST。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：Wise 比較圖只提供匯款數字並置的靜態類比。PROPOSED：績效圖依共用資料狀態規格，這張圖未驗證實績與估計的區分。
- 適用與禁忌｜績效圖、比較、預測及情境。依 [DS-DAT-003](../../data-storytelling/DESIGN_RULES.md#ds-dat-003)，以 ACTUAL（歷史實績）、ESTIMATED（估計）、PROJECTED（預測）、ILLUSTRATIVE（示意情境）標記實際出現的狀態與適用區段，可另搭配線型或其他非色彩標示。日期和報告期間另列，不可用來替代狀態。保留適用單位、期間、假設及來源；缺失按 [DS-DAT-002](../../data-storytelling/DESIGN_RULES.md#ds-dat-002) 處理。
- 驗證｜用同一期含實績及估計的案例，再檢查預測、示意、混合區段與靜態輸出可逐項辨識。

<a id="s03-022"></a>

### S03-022　方案徽章標用途

- 目的與優先級｜避免獎勵式誤導。MAY。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C03-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c03-s)。
- 證據界線｜DOCUMENTED：方案文字提供級別及適用條件。PROPOSED：徽章用途及文案；原站徽章外觀 UNVERIFIED。
- 適用與禁忌｜比較表。無證據不使用最佳。
- 驗證｜標籤對應清楚條件。

<a id="s03-023"></a>

### S03-023　非必要動態不可阻止查價

- 目的與優先級｜保障比較節奏。SHOULD。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C01-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c01-s)。
- 證據界線｜DOCUMENTED：首頁提供產品分流內容，未支持捲動與查價行為。PROPOSED：可暫停、可跳步及無動態查閱；原站動態 UNVERIFIED。
- 適用與禁忌｜捲動簡報。可暫停或直接跳步。
- 驗證｜關閉動態後摘要與表仍可讀。

<a id="s03-024"></a>

### S03-024　靜態備援保留必要小字

- 目的與優先級｜支援離線審閱。SHOULD。
- 證據與信心｜PROPOSED；中，取自視覺或內容類比。[BF01-C03-D](../../../research/phase-3c/BF01-WISE/EVIDENCE_INDEX.md#bf01-c03-d)。
- 證據界線｜OBSERVED：比較畫面呈現局部數字及條件。PROPOSED：可列印的資料等價；截圖不是匯出或離線測試。
- 適用與禁忌｜匯出。全表可另附。
- 驗證｜以列印確認口徑與來源。

<a id="s03-025"></a>

### S03-025　明確區分保障額與預估收益

- 目的與優先級｜控制誤讀。MUST。
- 證據與信心｜PROPOSED；低，只有文件或待驗推論。[BF02-C03-S](../../../research/phase-3c/BF02-REVOLUT/EVIDENCE_INDEX.md#bf02-c03-s)。
- 證據界線｜DOCUMENTED：方案頁說明部分保障和適用條件。沒有保險與投資收益比較版型的證據。PROPOSED：保障額與預估收益的標示及閱讀順序。
- 適用與禁忌｜財富或保險示例。必要：保障額和預估財務收益各有文字標籤、單位與條件；適用時再明示保證與非保證。建議：空間足夠時並欄，窄版可堆疊，保持各組的標題、數值、期間、假設與來源一起閱讀。比較口徑不同時以清楚區隔處理，避免共軸誤讀。
- 驗證｜寬版、窄版及靜態輸出都能從標籤區分保障、收益及保證性質，逐一追至條件與來源。
