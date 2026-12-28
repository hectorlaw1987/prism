# PRISM Phase 3C.1 修正與驗收

**文件修正通過，可送交 CP03 審批。** HEAD 與本機 `prism-v0.2.0` 為 d08c6f79bb194db666b64160f19b301f0e8d8127。CP03 未建立。

## R01　財務資料語意

S03-021 依 DS-DAT-003 要求明示 ACTUAL、ESTIMATED、PROJECTED、ILLUSTRATIVE 及其適用區段。日期不能代替狀態，同期可並存實績及估計。來源、單位、期間及假設仍保留。S03-025 必須區分保障額、預估收益，適用時另標保證及非保證。並欄屬版型建議，窄版可依語意堆疊。保留兩個規則 ID，並同步更新索引和簡報適配。 [S03 全文](../../design-system/styles/S03-bold-fintech/DESIGN_RULES.md#s03-021) · [呈現規格](../../design-system/styles/S03-bold-fintech/PRESENTATION_ADAPTATION.md)。

## R02–R03　錯誤狀態與連結回饋

兩風格均新增 input.error 和 input.errorFocusVisible。輸入值為 text.primary、表面及訊息底為 surface.primary。訊息、錯誤邊框和圖示用 semantic.negative，並提供可見錯誤文字、欄位關聯與 aria-invalid。焦點環外側留間隙，不覆蓋錯誤外框，且與同一核准宿主相鄰。只讀與停用用途分開。連結三態共用前後景，以單底線、加粗底線及雙底線分辨，鍵盤焦點另加環。

| 風格 | 錯誤文字 light／dark | 重新計算 |
|---|---|---|
| S02 | 7.81:1／8.87:1 | 108 PASS、10 NOT_APPLICABLE、0 FAIL |
| S03 | 7.70:1／9.32:1 | 108 PASS、10 NOT_APPLICABLE、0 FAIL |

每風格增 8 組已列配對；文字、內框／外框、圖示均計，適用的欄位文字和三類外側焦點環沿用既有配對。使用未四捨五入比值評估。影像及透明合成仍待實作核對。 [S02 色表](../../design-system/styles/S02-modern-premium/COLOR_PAIRING.md) · [S03 色表](../../design-system/styles/S03-bold-fintech/COLOR_PAIRING.md)。

## R04–R05　證據重分

Revolut 九條規則逐一區分 DOCUMENTED 內容（產品架構、匯款費用、報價條件及方案限制）與 PROPOSED 排列和行為。安全檢查記錄只代表存取限制；原站對比、密度、定位、徽章、重設、待更新、動態和保險版型均欠產品證據。同步修正選案、案例、來源檔、設計擷取、互動說明與研究綜合。Wise 16 條逐條記錄可見靜態資料結構及類比界線。S03-010、012、017 的排序、錯誤回饋、同步只是待驗 PRISM 行為。Wise 首頁另有觀察事件，不能外推至其他頁面的產品任務。

歷史原始量測保留。量測 JSON 中的 solid fill 只代表計算樣式或取樣元素的填色，不代表最終像素或同色以外的對比。98 筆原始事件中 97 筆在產品頁取得，1 筆是安全檢查頁的焦點事件。

## R06–R07　Token 與跨風格兼容

S03 的 8px 與 16px 原始值集中到 dimension.8、dimension.16。radius.control／spacing.inline、radius.panel／spacing.block 等語意 ID 繼續各自存在，均指向各自尺寸的共享 primitive。S02 的 primitive 保持原數量。新增 messageFg、messageBg 為可選槽，其餘錯誤及焦點共用原有槽。未修改 S01 或治理 schema；Phase 3F 再對齊組件 fallback、焦點及 ARIA 契約，實際跨風格切換仍待測。 [跨風格對照](CROSS_STYLE_COMPARISON.md)。

| 風格 | Primitive／Semantic／Component | 規則優先級 | 索引 o200k_base |
|---|---|---|---:|
| S02 | 73／71／39 | 4 MUST、16 SHOULD、4 MAY、1 EXPERIMENTAL | 961 |
| S03 | 70／70／39 | 6 MUST、17 SHOULD、2 MAY | 975 |

## R08–R09　核對結果

核對三層 JSON 與別名、狀態用途、對比、規則及索引連結、分詞長度、107 張 PNG 雜湊及忽略狀態。原有證據的量測、事件、清單與 PNG 均保留。Phase 3A、3B 及 S01 依 CP02 確認未修改。

C08、C11、C12、C17 在文件與數學驗證範圍恢復 VERIFIED。C02、C03 為文件與選案層級，明示 Revolut 只具文字覆蓋。C04、C06、C07、C21 維持 PARTIAL。其餘見 [驗收報告](AUDIT_REPORT.md)。真機、跨瀏覽器、鍵盤與讀屏、錯誤提示及跨風格切換仍待實作驗證；敬候 CP03 批准。
