# S04 研究規則

**PROPOSED**。以下為 PRISM 研究規格。

先遵循 [資料敘事規則](../../data-storytelling/RULE_INDEX.md) 與 [治理優先順序](../../../governance/RULE_PRECEDENCE.md)。MUST 僅適用於其觸發條件。

<a id="s04-001"></a>

### S04-001　標題、導語、署名依序排列

- 目的與優先級｜快速辨識論題與責任。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C01](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c01)。OBSERVED：C01 開場可見標題、導語、署名；PRISM 採用明確線性順序。
- 適用與禁忌｜開場。圖集開場可用簡短導語。
- 驗證｜窄版首屏讀出論題，往下第一段前找到署名。

<a id="s04-002"></a>

### S04-002　正文維持獨立閱讀欄

- 目的與優先級｜降低跨行追視。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C01](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c01)。OBSERVED：C02 正文樣本寬 676／468／358px。INFERRED：獨立閱讀欄可保留圖文層次；正文寬度上限為 PRISM 提案。
- 適用與禁忌｜長文。寬表移出正文欄。
- 驗證｜三視窗量主欄，檢查無全頁橫捲。

<a id="s04-003"></a>

### S04-003　每節以回答一個問題的小標起首

- 目的與優先級｜建立可掃讀路徑。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C01](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c01)。OBSERVED：C01 只支持開場分層。以問題寫章節小標是 PRISM 提案。
- 適用與禁忌｜多段分析。相鄰段落無新命題時合併。
- 驗證｜只讀小標能重述分析順序。

<a id="s04-004"></a>

### S04-004　以無襯線排列數字欄與圖標

- 目的與優先級｜保留視覺精度。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C01](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c01)。DOCUMENTED：FT 公開資料只支持追蹤用途；金融數字字體、圖表標籤與對齊為 PRISM 提案。
- 適用與禁忌｜金融專文。正文中的短數值保留正文家族。
- 驗證｜同列小數點及正負號可比對。

<a id="s04-005"></a>

### S04-005　圖說緊鄰圖並保留來源與口徑

- 目的與優先級｜避免引用斷裂。MUST。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C01](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c01)。DOCUMENTED：FT 公開資料只支持追蹤用途。圖說鄰近與標籤依 [DS-VIS-005／DS-DAT-001／004](../../data-storytelling/RULE_INDEX.md) 採用。
- 適用與禁忌｜資料圖與正文。跨頁印刷需重複必要註記。
- 驗證｜單獨閱讀每張圖可找到單位及來源。

<a id="s04-006"></a>

### S04-006　標題下列日期、資料截至日及作者

- 目的與優先級｜區分文章時間與資料時間。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C02](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c02)。OBSERVED：C02 可見署名。分開出版日、資料截至日及作者是 PRISM 提案。
- 適用與禁忌｜投資長文。僅有修改時間須標明。
- 驗證｜請讀者指出資料期間及版本。

<a id="s04-007"></a>

### S04-007　使用短摘句標示論證轉折

- 目的與優先級｜讓讀者察覺段落意義。MAY。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C02](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c02)。OBSERVED：C02 可見圖文分層。摘句標示論證轉折是 PRISM 提案。
- 適用與禁忌｜敘事停點。重大風險須保留在正文。
- 驗證｜移除摘句後語意仍完整。

<a id="s04-008"></a>

### S04-008　窄版旁註緊接含引用的段落

- 目的與優先級｜維持線性閱讀。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C01](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c01)。OBSERVED：C01 可見公開片段。旁註回流及 DOM 位置是 PRISM 提案。
- 適用與禁忌｜窄版旁註。將旁註置於含引用段落之後、下一個正文節點之前；同段多註依引用次序排列。寬版視覺移入旁欄時維持 DOM 順序；一般文字不強制加入 Tab 順序。
- 驗證｜在 390px 及停用版型樣式時以 DOM 和鍵盤依序讀完參照段、旁註、下一段；若使用跳轉連結，以回返連結回到原參照。

<a id="s04-009"></a>

### S04-009　提供本地註腳連結及返回點

- 目的與優先級｜讀者查核後能續讀。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C01](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c01)。UNVERIFIED：C01 的候選 SECTION 未證實編號、跳轉或回返。雙向註腳是 PRISM 提案。
- 適用與禁忌｜引文與註釋。投影片短來源可就地顯示。
- 驗證｜跳往第二條註腳再返回原句。

<a id="s04-010"></a>

### S04-010　依論證編排 DOM 順序

- 目的與優先級｜確保縮欄時順序一致。MUST。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C03](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c03)。DOCUMENTED：C03 文字支持開場與攝影署名；DOM 讀序由 PRISM 定義，並依 [DS-A11Y-005](../../data-storytelling/DESIGN_RULES.md#ds-a11y-005)。
- 適用與禁忌｜圖文並列。並列的獨立附錄可移至章末。
- 驗證｜窄版與停用樣式皆為論點、證據、註記。

<a id="s04-011"></a>

### S04-011　跨欄展示一張附圖說的圖

- 目的與優先級｜交代用例或市場脈絡。MAY。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C03](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c03)。DOCUMENTED：C03 文字支持攝影署名；跨欄與圖說位置是 PRISM 提案。
- 適用與禁忌｜有實證意義的影像。純裝飾圖不能代替金融圖。
- 驗證｜遮去圖仍可提取核心論點，圖說可辨識功能。

<a id="s04-012"></a>

### S04-012　提供可跳轉的章節清單

- 目的與優先級｜讓長篇文章可重入。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C01](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c01)。UNVERIFIED：C01 未操作章節導覽。章節清單與可見落點是 PRISM 提案。
- 適用與禁忌｜篇幅逾三節。短評用線性閱讀即可。
- 驗證｜跳轉後標題在固定列下方可見。

<a id="s04-013"></a>

### S04-013　明列實績、估計、預測及示意區段

- 目的與優先級｜避免時間標籤暗示資料地位。MUST。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C01](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c01)。DOCUMENTED：FT 資料計畫提供追蹤背景。發布必要條件依 [DS-DAT-003](../../data-storytelling/DESIGN_RULES.md#ds-dat-003)。
- 適用與禁忌｜績效或現金流。全年只有單一狀態可在圖首清楚標一次。
- 驗證｜同期間實績與估計可並列識別，依 DS-DAT-003。

<a id="s04-014"></a>

### S04-014　相鄰比較費率、追蹤口徑與期間

- 目的與優先級｜避免敘事先後掩蓋條件。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C01](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c01)。DOCUMENTED：FT 資料屬時間序列。ETF 費率和追蹤比較為 PRISM 提案。
- 適用與禁忌｜ETF 深度文章。無同口徑時改分組解釋。
- 驗證｜兩標的的比較基準能從同一視區找到。

<a id="s04-015"></a>

### S04-015　在首段後放可推翻的條件

- 目的與優先級｜防止敘事把推論定為結果。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C02](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c02)。OBSERVED：C02 有圖文分層。投資論點的可推翻條件是 PRISM 提案。
- 適用與禁忌｜股票投資論點。純歷史記事可放限制與解釋。
- 驗證｜能指出一項觀測會改變論點。

<a id="s04-016"></a>

### S04-016　把前導假設與基準圖相鄰

- 目的與優先級｜區分時序與解釋。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C01](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c01)。DOCUMENTED：FT 有追蹤用途。假設與基準圖的擺位是 PRISM 提案。
- 適用與禁忌｜宏觀評論。方法很長可附錄，核心條件原地。
- 驗證｜逐句核對假設與資料的對應。

<a id="s04-017"></a>

### S04-017　先解釋比較分母，再放同口徑小圖

- 目的與優先級｜讓密集比較可掃讀。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C03](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c03)。OBSERVED：FT 可見分析問題分類。共同比較口徑依 [DS-NAR-003](../../data-storytelling/DESIGN_RULES.md#ds-nar-003)，分母與小圖的順序為 PRISM 提案。
- 適用與禁忌｜行業長文。不可排名時以序列或分組呈現。
- 驗證｜檢查排序、共軸與參考期間。

<a id="s04-018"></a>

### S04-018　固定表頭語意並提供局部橫移

- 目的與優先級｜保留比較所需欄位。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C01](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c01)。DOCUMENTED：FT 資料支持追蹤用途；窄表局部橫移及語意表頭由 PRISM 擬定，依 [DS-A11Y-005](../../data-storytelling/DESIGN_RULES.md#ds-a11y-005)。
- 適用與禁忌｜窄版金融表。單欄可重排時以清單加欄名。
- 驗證｜390px 逐欄讀值並返回列名。

<a id="s04-019"></a>

### S04-019　分開保障額與預估回報，標保證性

- 目的與優先級｜避免不同承諾混同。MUST。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C02](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c02)。依 [Phase 3C.1](../../../research/phase-3c/REMEDIATION_REPORT.md) 的保險資料語義。FT 氣候情境只支持單題入口，無保險呈現證據。
- 適用與禁忌｜保險示意。窄版可直排，標籤與單位仍相鄰。
- 驗證｜同找保障、保證現金值與非保證預測。

<a id="s04-020"></a>

### S04-020　容許中文標題多行及局部語言標記

- 目的與優先級｜維持完整意思。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C03](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c03)。DOCUMENTED：Kinfolk C03 有訪談文字；繁中斷行及局部 lang 是 PRISM 提案。
- 適用與禁忌｜雙語標題。固定畫面可改為短標加完整副標。
- 驗證｜長繁中及英文基金名皆無截斷。

<a id="s04-021"></a>

### S04-021　正文留一段可理解的摘要

- 目的與優先級｜讀者先評估研究可信度。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C01](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c01)。OBSERVED：C01 有導語。保留方法及重大限制摘要由 PRISM 擬定，依 [共用揭露規則](../../data-storytelling/DESIGN_RULES.md#ds-int-006)。
- 適用與禁忌｜方法及資料限制。詳細程序可獨立展開。
- 驗證｜關閉互動後仍看得到材料限制。

<a id="s04-022"></a>

### S04-022　先寫圖欲回答的問題再選圖形

- 目的與優先級｜圖形服從比較任務。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C03](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c03)。OBSERVED：Visual Vocabulary 顯示依分析問題分組的選圖入口。INFERRED：可用圖表要回答的問題引導選型。手機排版與分類點按未獲支持。
- 適用與禁忌｜圖表解讀。資料規模太小可用有標籤的表。
- 驗證｜只看問題與圖標題可辨認比較。

<a id="s04-023"></a>

### S04-023　以鄰近的資料表承載精確值

- 目的與優先級｜照顧精讀與審閱。MAY。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C03](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c03)。OBSERVED：FT 呈現按問題分組。精確值附表及共享資料鍵由 PRISM 擬定，依 [DS-DAT-005](../../data-storytelling/DESIGN_RULES.md#ds-dat-005)。
- 適用與禁忌｜長文中的比較視圖。重複附表要連回原圖。
- 驗證｜對抽查同一資料鍵及口徑。

<a id="s04-024"></a>

### S04-024　每頁保留主句、證據與重大限定

- 目的與優先級｜轉為簡報仍能追溯。SHOULD。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE01-C02](../../../research/phase-3d/IE01-KINFOLK/CASE_STUDIES.md#ie01-c02)。OBSERVED：C02 可見標題與圖文分層。摘錄分頁及同頁限定是 PRISM 提案，依 [共用揭露規則](../../data-storytelling/DESIGN_RULES.md#ds-int-006)。
- 適用與禁忌｜16:9 摘錄。重大限定與主句同頁可見；次要方法可分頁，引用短註及追查路徑留在當頁。
- 驗證｜隔離單張，以圖說與來源定位證據，並讀出主張與足以改變解讀的限定。

<a id="s04-025"></a>

### S04-025　試作離散章節定位提示

- 目的與優先級｜長文可辨閱讀位置。EXPERIMENTAL。
- 證據與信心｜PRISM 規則為 PROPOSED。[IE02-C02](../../../research/phase-3d/IE02-FINANCIAL-TIMES/CASE_STUDIES.md#ie02-c02)。OBSERVED：FT 桌面 Start 後進入目標說明。閱讀進度與章節定位是 PRISM 實驗提案，原站行為 UNVERIFIED。
- 適用與禁忌｜捲動進度。禁止挾持捲動；減少動態時靜態連結。
- 驗證｜前進後退及無動態時保持落點。
