# PRISM-3A.1 獨立稽核

稽核日期為 2026-12-23，香港時間。重新查核本機檔案、原始任務附件、逐張 PNG、證據索引、既有公開連結及 37 條規則。歷史稽核報告原樣保留。

**判定**：15 項 VERIFIED、4 項 PARTIAL、1 項 UNVERIFIED、0 項 FAIL。文件可供審批檢查點。完整證據重現、外部分發權利及實作符合性仍有未驗證範圍。

## A01　證據持久性

- 37 個 PNG 均存在，Pillow 完整驗證並解碼，所有尺寸符合索引。27 個代表視圖覆蓋九案各三尺寸，另有 10 個互動畫面。
- 共 36 個不同的 SHA-256。DS02-C03-BEFORE 與 DS02-C03-D 的位元完全相同；兩個檔案與原記載時間保留，算一份不同影像內容。
- 全部 PNG 由儲存庫的 `.gitignore` 忽略，且不在 Git index。PNG 沒有內嵌時間標記，時間和 viewport 來源為原證據索引。這次驗得的是目前檔案的內容、尺寸和雜湊。
- 清單對 37 檔記錄來源、捕捉狀態、尺寸、權利限制及規則。18 檔被全文直接引用，另 19 檔作同案脈絡。文字證據的連結不藉由截圖自動證明。
- 檢查原有 52 個不同的公開網址，50 個連到預期公開目標。Observable Plot 轉到官方文件。Earth Engine 轉往登入，VizSweet frame 直連回傳 HTTP 404；已改用公開案例入口並把舊址和狀況保留為歷史紀錄。連通性查詢跟隨轉址，HEAD 失效時再用一般 GET。未登入或嘗試繞過限制。

[證據清單](EVIDENCE_MANIFEST.json) · [Human Terrain 查核](DS02-PUDDING/CASE_STUDIES.md) · [VizSweet 歷史入口](DS03-IIB/EVIDENCE_INDEX.md#ds03-c01-d)。

<a id="recapture"></a>

### 補拍程序

1. 依清單確認案號、原始來源、截圖狀態、DPR、CSS 尺寸及歷史擷取時間。保留原 ID、原雜湊和缺件紀錄。補拍使用新證據 ID、實際時間、實際 URL 與獨立的雜湊。
2. 從公開案例頁進入。使用 1440×900、1024×768 或 390×844、DPR 1，記錄瀏覽器版本及是否模擬觸控。以可辨識段落定位，原捲動像素只作提示。畫面若受共享條款限制，保留允許的文字觀察或雜湊狀態。
3. OWID 對照折線、CO₂ 對 GDP 散佈、電力涵蓋率圖之預設模式及年份。互動補拍記錄 Life expectancy 指標卡的收合、開關觸發及展開。Pudding 定位 Yard-sale 雙玩家比較、Human Terrain 的人口圖和 AI 文章面板前中後。IIB 從外洩圖的預設到 filter 清單及 finance 篩選，另定位金額圖與文化色彩矩陣。
4. 頁面版本、資料、覆蓋視窗或嵌入服務若已改變，寫下差異和能查核的狀態。遇到登入或無法載入，記為缺件或不可公開補拍，保留現有證據及關聯。網站變更後的畫面只能證明補拍當刻的狀態。
5. 本機落地後重跑解碼、尺寸、SHA-256、`git check-ignore`、`git ls-files` 和引用檢查。截圖留於 Git 忽略路徑。依[研究方法](../../governance/RESEARCH_PROTOCOL.md)及來源條款處理使用範圍。

## A02　37 條規則逐條審查

19 MUST、13 SHOULD、4 MAY、1 EXPERIMENTAL。全部 ID 保留，證據分類維持 PROPOSED。MUST 是在適用條件成立時的建議發布要求，未將審查優先級或推論寫成擁有人確認。逐條比對規則語意、來源錨點、適用、禁忌、可重做的判定及其他規則分工。

| 規則 | 優先級 | 證據判讀 | 審查後的修訂 |
|---|---|---|---|
| [DS-VIS-001](../../design-system/data-storytelling/DESIGN_RULES.md#ds-vis-001) | SHOULD | 可見共同軸，無法證明跨頁一律同尺度。 | 限定口徑相同，改以繪圖區相對位置驗值。 |
| [DS-VIS-002](../../design-system/data-storytelling/DESIGN_RULES.md#ds-vis-002) | MAY | 文化矩陣展示概念編碼，沒有證明作者的製作順序。 | 列為概念任務的選項，以圖及表查同一結果。 |
| [DS-VIS-003](../../design-system/data-storytelling/DESIGN_RULES.md#ds-vis-003) | SHOULD | 案例支持可見層級，原本的 5 秒門檻未測。 | 移除五秒門檻，驗收讀者辨認題目、編碼及尺度。 |
| [DS-VIS-004](../../design-system/data-storytelling/DESIGN_RULES.md#ds-vis-004) | SHOULD | 桌面並欄、行動堆疊可直接對照。 | 把重點限定為窄版比較構圖，查桌面／手機尺度；無障礙底線交由 A11Y-005。 |
| [DS-VIS-005](../../design-system/data-storytelling/DESIGN_RULES.md#ds-vis-005) | SHOULD | 畫面支持主次位置。來源欄位與操作由其他規則管轄。 | 負責圖卡層級與入口；來源欄位由 DAT-004 定義，開合由 INT-006 定義。 |
| [DS-NAR-001](../../design-system/data-storytelling/DESIGN_RULES.md#ds-nar-001) | SHOULD | 以手錶帶出問題，並未排除結論先行的編排。 | 允許問題與證據同畫面，結論先行時還需條件與證據入口。 |
| [DS-NAR-002](../../design-system/data-storytelling/DESIGN_RULES.md#ds-nar-002) | MAY | 案例展示由個人經驗進入模擬，單例代表性須另驗。 | 查單例在整體的位置及支持整體結論的證據。 |
| [DS-NAR-003](../../design-system/data-storytelling/DESIGN_RULES.md#ds-nar-003) | MUST | 散佈圖支持關聯的例證，因果界線是 PRISM 的資料要求。 | 比較描述、假設與有依據的因果主張分別驗證。 |
| [DS-NAR-004](../../design-system/data-storytelling/DESIGN_RULES.md#ds-nar-004) | MAY | 前後畫面顯示切換入口，焦點與鍵盤行為待實測。 | 補前、中畫面；允許相鄰段落，不以面板切換本身作必要條件。 |
| [DS-NAR-005](../../design-system/data-storytelling/DESIGN_RULES.md#ds-nar-005) | SHOULD | 案例具情境控制，重跑與可比條件是建議。 | 模型可重算才做敏感度；示意標記與互動重設由其他規則負責。 |
| [DS-NAR-006](../../design-system/data-storytelling/DESIGN_RULES.md#ds-nar-006) | SHOULD | AI 實驗呈現反覆失誤，決策節點來自建議及獨立流程參考。 | 按研究節點記錄保留、改題或停止的依據。 |
| [DS-ENC-001](../../design-system/data-storytelling/DESIGN_RULES.md#ds-enc-001) | MUST | 案例只證明大小控件語意，無法驗證縮放公式。 | 以零與倍數樣本查面積；形狀標記的例外需明示。 |
| [DS-ENC-002](../../design-system/data-storytelling/DESIGN_RULES.md#ds-enc-002) | MUST | 時間軸可見，等時間差等距是設計契約。 | 只約束表達經過時間的刻度。測不等間隔和缺口。 |
| [DS-ENC-003](../../design-system/data-storytelling/DESIGN_RULES.md#ds-enc-003) | MUST | OWID 是百分比分級色圖，Human Terrain 是絕對量空間編碼對照。 | 限定共口徑率、密度或平均，並加地理絕對量的對照案例。 |
| [DS-ENC-004](../../design-system/data-storytelling/DESIGN_RULES.md#ds-enc-004) | MUST | 矩形比較可見，無法由面積證明是同一整體。 | 拆開可加總部分整體與不可相加的量級對照。 |
| [DS-ENC-005](../../design-system/data-storytelling/DESIGN_RULES.md#ds-enc-005) | MUST | 案例支持雙軸定義。第三編碼只在存在時需解釋。 | 只有第三編碼實際存在才要求圖例，仍保留兩軸、尺度及期間。 |
| [DS-ENC-006](../../design-system/data-storytelling/DESIGN_RULES.md#ds-enc-006) | SHOULD | 環形色塊和索引可見，無法證明逐格色覺可及性。 | 將色義詞典與非顏色等價資訊分開。 |
| [DS-INT-001](../../design-system/data-storytelling/DESIGN_RULES.md#ds-int-001) | SHOULD | IIB 圖支持密集標記的動機，沒有證明工具提示等價入口。 | 允許直接詳情。以相同點的三種取值途徑驗證，未將圖面視作等價證明。 |
| [DS-INT-002](../../design-system/data-storytelling/DESIGN_RULES.md#ds-int-002) | SHOULD | 有序列面板和確實的 finance 篩選畫面，匯出同步仍屬設計要求。 | 新增 finance 結果作補充，測空集合和重設，清楚說明自動改尺。 |
| [DS-INT-003](../../design-system/data-storytelling/DESIGN_RULES.md#ds-int-003) | SHOULD | 可見年份和播放入口，原站完整鍵盤途徑未驗。 | 滑桿啟用時要求不拖曳的可達入口，測越界回饋及狀態同步。 |
| [DS-INT-004](../../design-system/data-storytelling/DESIGN_RULES.md#ds-int-004) | SHOULD | Yard-sale 支持有參數及重設的情境，沒有測取消運算。 | 以重設、過時結果與基準驗證操作，敏感度文意交由 NAR-005。 |
| [DS-INT-005](../../design-system/data-storytelling/DESIGN_RULES.md#ds-int-005) | EXPERIMENTAL | 案例未查明 sticky 時機與快速跳步行為，僅支持探索。 | 列為實驗項目，驗往返、跳步、鍵盤離開和靜態路徑。 |
| [DS-INT-006](../../design-system/data-storytelling/DESIGN_RULES.md#ds-int-006) | SHOULD | 前後有收合及展開；鍵盤時的狀態與焦點待測。 | 補按前與按住畫面；以可見／可讀狀態驗證，必讀資訊保留。 |
| [DS-INT-007](../../design-system/data-storytelling/DESIGN_RULES.md#ds-int-007) | MAY | 危機說明支持連接脈絡的需要，未驗原圖互動標註。 | 以穩定資料鍵和日期串連註記，驗證切換後的定位。 |
| [DS-DAT-001](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-001) | MUST | GDP 圖支持特定價格基年，並未要求每項量都有貨幣欄。 | 價格基年等欄位只在適用時提供，重算代表值。 |
| [DS-DAT-002](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-002) | MUST | OWID 展示 No data，未穩定證明四種缺失都可區分。 | 驗零、缺測、抑制與不適用，在輸出保留原狀態。 |
| [DS-DAT-003](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-003) | MUST | 模擬與歷史背景可對照，四分類是 PRISM 契約。 | 四態依實際資料啟用，檢查切點與多通道標示。 |
| [DS-DAT-004](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-004) | MUST | 展開畫面和文字資料卡支持出處與方法入口。 | 規範可追溯欄位，靜態輸出也能循圖找到版本與變換。 |
| [DS-DAT-005](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-005) | MUST | AI 實驗揭示風險，未證成整體都採用同一格式化。 | 允許不同顯示精度並保留共同原值，避免多視圖數值歧義。 |
| [DS-DAT-006](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-006) | MUST | 散佈圖支持對數軸例子，條圖的零基線是獨立的編碼要求。 | 條圖零線與位置圖的截軸分開，驗正零負與轉換軸。 |
| [DS-DAT-007](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-007) | MUST | 供電案例提供估計背景，原圖未展示區間。 | 明分有區間與區間未知，未提供時查文字與資料表。 |
| [DS-DAT-008](../../design-system/data-storytelling/DESIGN_RULES.md#ds-dat-008) | MUST | 案例具虛構連結和錯誤圖例，驗證清單屬建議。 | 發布前校驗主要聲稱、連結及互動，未核實內容標示並排除於已驗證結論。 |
| [DS-A11Y-001](../../design-system/data-storytelling/DESIGN_RULES.md#ds-a11y-001) | MUST | 靜態矩形圖只證明視覺備援，沒有證明可供讀屏等價閱讀。 | 將靜態可視畫面與可獨立閱讀的文字／資料等價分開。 |
| [DS-A11Y-002](../../design-system/data-storytelling/DESIGN_RULES.md#ds-a11y-002) | MUST | 文化色彩案例只展示色相與索引，驗收條件另依 W3C。 | 以非色彩途徑判讀，對比由無障礙規格提供。 |
| [DS-A11Y-003](../../design-system/data-storytelling/DESIGN_RULES.md#ds-a11y-003) | MUST | 過渡畫面支持有動態，無法證明原站遵循 reduced motion。 | 保留減少動態與暫停條件，驗證同一終態與焦點。 |
| [DS-A11Y-004](../../design-system/data-storytelling/DESIGN_RULES.md#ds-a11y-004) | MUST | 作者文件支持方向鍵，不能視為全功能稽核。 | 逐功能測鍵盤，不以作者方向鍵宣告代替驗收；限定路徑例外。 |
| [DS-A11Y-005](../../design-system/data-storytelling/DESIGN_RULES.md#ds-a11y-005) | MUST | IIB 縮圖和地圖對照能看見版面代價，未證實 320 px 或讀屏。 | 增加立體地圖窄版對照，明示二維區域例外並驗 320 CSS px 及文字間距。 |

### 重疊與衝突

- **來源／揭露**：VIS-005 管圖卡層級，INT-006 管開合，DAT-004 管可追溯欄位。必要限制前置，次要方法才收合。
- **窄版／等價內容**：VIS-004 管比較版型，A11Y-005 管窄版及放大時的可用性底線，A11Y-001 管靜態或不用操作時的等價內容。
- **情境／重設**：NAR-005 管敏感度與對照說明，INT-004 管狀態、重設和運算結果，DAT-003 管資料狀態。無法估計時不以示意取代證據。
- **色義／可及性**：ENC-006 管類別與色義字典，A11Y-002 管必要的非色彩途徑。領域原色可保留，判讀仍有等價線索。
- **條件衝突**：原 ENC-004 一律強調總量，容易和不可加總案例相衝；現限定為有效整體。原 DAT-007 的圖表應提供範圍與「無量化區間」取捨相衝；現明確揭示未知。原 INT-001 的工具提示與直接數字標籤有適用衝突；現先看是否需要額外取值。
- **證據超出**：IIB 氣泡未核實原站的直徑或面積公式，工具提示與鍵盤也未驗證。The Pudding 的案頁及靜態截圖沒有證明 sticky 觸發與焦點行為。規則中將這些明示為可驗的 PRISM 方案，保留來源觀察的限度。未發現須刪除 ID 的完全重複規則。

## A03　優先順序

依資料完整性、無障礙、資訊清晰、敘事成效、視覺美學、動態裝飾裁決。當次明確使用者要求覆蓋可酌情調整的美學預設，所有資料完整性條件仍適用。靜態備援、跨口徑比較及高密度互動的例外見[規則裁決順序](../../governance/RULE_PRECEDENCE.md)。

## A04　索引及載入

37 條索引包含優先級、任務、觸發條件及全文連結。包含標題、表格、Markdown 連結與換行的整檔以 `o200k_base` 規則量度為 **1769 tokens**（4548 UTF-8 bytes），低於 2,000 的目標。規則可按任務逐層載入。 [規則索引](../../design-system/data-storytelling/RULE_INDEX.md) · [按需載入規格](../../governance/CONTEXT_LOADING_PROTOCOL.md)。

## A05　Phase 3A 驗收重評

VERIFIED 表示可對照原檢查項目的現存證據；PARTIAL 表示部分已查核或證據覆蓋有限；FAIL 表示可確認不符合；UNVERIFIED 表示現有材料不足以判定。

| Gate | 判定 | 查核結果 |
|---|---|---|
| G01 | VERIFIED | Git 根目錄是指定路徑，獨立 .git，HEAD 指向 main 且尚無提交。 |
| G02 | VERIFIED | 按原始附件逐項比對 S01–S07 的 ID、順序和核准名稱。 |
| G03 | VERIFIED | 逐筆比對原始 30 筆評分，點數、平均、中位數、眾數及分布重算一致。 |
| G04 | VERIFIED | 三個指定出版者、九案對得上來源登錄、索引及可達的主要案例頁。 |
| G05 | VERIFIED | 每站恰三案，具視覺、圖表、敘事、互動和技術段落；次要入口狀況另列。 |
| G06 | VERIFIED | 37 檔的索引 URL、時間戳格式及香港時區可核對。時間是歷史記錄，PNG 無內嵌時間可獨立驗證。 |
| G07 | VERIFIED | 27 個代表畫面涵蓋九案 × 三視窗，37 個 PNG 都能解碼且符合像素尺寸。跨瀏覽器及真機未測。 |
| G08 | PARTIAL | 三套序列的初始和完成畫面可見。OWID 的期間畫面只證明按鈕狀態有變；IIB 的按下時點依原紀錄，沒有原始事件流可核驗按住或確切轉場。 |
| G09 | PARTIAL | 已分實測、文件、目測與不可用。可複核 PNG 尺寸與視覺結果，未隨證據保存原始 DOM/CSS、執行時事件或獨立時間記錄。 |
| G10 | VERIFIED | 37 個唯一 ID、有效證據引用及測試條件，全數維持 PROPOSED。已加優先級、限定未證成的來源推論。 |
| G11 | VERIFIED | 10 種選圖意圖及限制可查。 |
| G12 | VERIFIED | 5 種敘事模式列有證據或建議、取捨及測試方式。 |
| G13 | VERIFIED | 7 種互動規格。已明示滾動方案的實驗性與工具提示等價條件。 |
| G14 | VERIFIED | 完整性規格涵蓋口徑、狀態、缺失、來源、區間和一致性。 |
| G15 | VERIFIED | 無障礙需求及測試方法已記錄。驗收只確認規格存在，未測 WCAG 符合性。 |
| G16 | VERIFIED | 7 項候選技術附範圍、授權及尺寸口徑，未選定或安裝堆疊。 |
| G17 | PARTIAL | 37 PNG 均忽略且無追蹤，各組有權利限制。全頁截圖及嵌入素材的逐件再散布權利未確認。 |
| G18 | VERIFIED | 當前交付只含治理、研究、規格、清單及既有 PNG，無生產程式或套件設定。 |
| G19 | UNVERIFIED | Phase 3A 缺少其他工作區的前後基線，無法獨立證明其歷史範圍。本輪寫入限於 PRISM。 |
| G20 | PARTIAL | 本機查無 remote 設定和部署檔。缺少先前託管或部署系統的稽核紀錄，無法核驗全部外部歷史。 |

### 原始評分與完整性

從原始附件獨立擷取並逐筆比對[美學證據](../../governance/AESTHETIC_DNA.md)。30 筆合計 111，平均 3.7／5，中位數 4，唯一眾數 5，最小 1、最大 5。各級分布依序為 2、5、4、8、11 筆。4–5 分共 19 筆，占 63.3%。這些數字和三個研究來源皆獲 5 分為觀察；具體字體、配色、動態及版型偏好仍待確認。

檢查全庫 Markdown 本機鏈結及錨點、證據檔與清單、規則交叉引用、清單 JSON 解析、Git 忽略及雜湊。本輪的技術檢查結果與專案層的建議採納分開。保留跨瀏覽器、實體裝置、鍵盤、讀屏及 WCAG 2.2 AA 實測為未驗證，留待後續獲准的實作和基準測試。

### 檢查點

文件可供 Hector 與 ChatGPT 審閱。Phase 3A.1 的檢查點須等批准，暫不暫存或提交。截圖本機保存，取得對應使用權前不再散布。來源與畫面會改版，檢查點保存的是可追溯的研究紀錄。
