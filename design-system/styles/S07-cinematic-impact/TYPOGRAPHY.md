# CJK 與數據字體

PROPOSED。

| 語系 | 語意 ID | 字族 |
|---|---|---|
| en | typography.family.latin | system-ui, Aptos, sans-serif |
| zh-Hant | typography.family.zhHant | PingFang TC, Noto Sans TC, sans-serif |
| zh-Hant-HK | typography.family.zhHantHK | PingFang HK, Noto Sans HK, sans-serif |
| zh-Hans | typography.family.zhHans | PingFang SC, Noto Sans SC, sans-serif |
| ja | typography.family.ja | Hiragino Sans, Noto Sans JP, sans-serif |
| ko | typography.family.ko | Apple SD Gothic Neo, Noto Sans KR, sans-serif |

宣告文檔及混合片段 lang。香港使用 zh-Hant-HK 優先規則。zh-Hans 正文獨立用簡中字族。長標以語意詞組換行，保留標點禁則，英文代碼可選斷點，貨幣與數值相鄰。金融欄以 tnum 或等寬備援及小數點右對齊；單位、幣別、正負號與百分比格式全欄一致。窄版密表只在具名容器橫移，圖說、來源和引用留在原圖附區。區域字形與真機渲染待驗。

長 CJK 主標允許三行以上並自動增高，空間不足即移到媒體下方實底。手機更換裁切錨點，保持主體與正文各有空間。
