# 字體與地域設定

所有字級、字重及備援順序均為 PROPOSED。語言標記屬功能必要條件；字型選擇可按系統覆蓋及授權替換。renderer 根據 HTML lang 設定主語言，在具有不同語言的實質片段另標記。

| 呈現模式 | 主標語意 token | 內文與次標 | 使用條件 |
|---|---|---|---|
| 16:9 HTML 投影片 | typography.heading.slide，44–64 px 等效尺度／1.2 | 正文按投影距離調整，次標由 heading.section 起測。 | 以 16:9 內容安全區與輸出尺寸選值。長標換行或拆頁。 |
| 捲動簡報 | typography.heading.scroll，32–48 px／1.22 | body、heading.section、caption。 | 依可用寬度，窄版允許自然換行。 |
| 互動研究報告 | typography.heading.hero，36–56 px／1.18 | body 16 px／1.6、heading.section 28 px／1.3、caption 14 px／1.5。 | 以報告正文、精確數值及方法可讀為先。 |

| lang | 語意 token | 建議 fallback 順序 |
|---|---|---|
| en | typography.family.latin | system-ui → sans-serif |
| zh-Hant | typography.family.zhHant | Noto Sans TC → PingFang TC → Microsoft JhengHei → sans-serif |
| zh-Hant-HK | typography.family.zhHantHK | PingFang HK → Noto Sans HK → Noto Sans TC → Microsoft JhengHei → sans-serif |
| zh-Hans | typography.family.zhHans | Noto Sans SC → PingFang SC → Microsoft YaHei → sans-serif |
| ja | typography.family.ja | Noto Sans JP → Hiragino Sans → Yu Gothic → Meiryo → sans-serif |
| ko | typography.family.ko | Noto Sans KR → Apple SD Gothic Neo → Malgun Gothic → sans-serif |

CJK 字距先採 0，正文欄寬從 40ic 起測並允許窄欄收縮。英文與代碼可使用不同字族。比較欄採右對齊，字型支援時使用 tabular-nums。金額與百分比依共用資料口徑統一，精度不由呈現模式決定。

| 待實測樣本 | 驗收條件 |
|---|---|
| 長繁中標題「跨區域供應鏈風險及現金流壓力敏感度比較」 | 在投影片安全區內自然換行、無裁切。港式繁體測同文替換 lang 的字形結果。 |
| 簡中標題「跨区域供应链风险与现金流压力敏感度比较」 | 對照 zh-Hans 與繁中備援。標點和換行符合語境。 |
| 混排「季度回顧 Q3 FY2026｜負債 / Net debt」 | 中英文不撞行。200% 字體縮放仍保留標題和對照關係。 |
| 金融數字「−1,204.50」「12.05%」「HK$ 3,500.00」 | 符號、單位與精度完整，表內小數點可比較。 |
| 密集比較表、390 與 320 CSS px | 表頭及數值可查，局部捲動或等價重排，排除讀序倒置和全頁溢出。 |
| 日文、韓文及缺少首選字型 | 檢查語言標記、字元及後備順序，記錄實際平台和字形來源。 |

以上是待測條件。本輪只有文件及 token 驗證。
Geist Fonts 的公開儲存庫列 OFL 1.1；Noto CJK 依對應字型的 OFL 檔案授權。系統內建字體只作當機 fallback。各站其他字型名稱、像素或品牌畫面不構成分發權。 [Geist](https://github.com/vercel/geist-font) · [Noto CJK](https://github.com/notofonts/noto-cjk)。
