# 字體、數值與語言

**PROPOSED**。以下為 PRISM 研究規格。

| 語言 | 對應 token | 備援順序 |
|---|---|---|
| en | typography.family.latin | Georgia, Cambria, serif |
| zh-Hant | typography.family.zhHant | "Noto Serif TC", "Songti TC", "PMingLiU", serif |
| zh-Hant-HK | typography.family.zhHantHK | "Noto Serif HK", "Songti TC", serif |
| zh-Hans | typography.family.zhHans | "Noto Serif SC", "Songti SC", "SimSun", serif |
| ja | typography.family.ja | "Noto Serif JP", "Hiragino Mincho ProN", "Yu Mincho", serif |
| ko | typography.family.ko | "Noto Serif KR", Batang, serif |

正文採襯線 1.125rem／1.7；控制、字幕、表格用介面無襯線。 字幕與註腳以 0.875rem／1.5 為提案起點，資料來源用次文色。正文以 66ch／38ic 為上限；ic 不可用時用同一欄寬換算，並測不同字族實際行長。長繁中標題允許增加行數，混合中文字詞與英文基金代碼應依語言斷行。宣告文件與局部 lang，保留香港、繁中、簡中、日韓優先順序。數字欄採 tnum、右齊並對齊小數位，保留負號、貨幣及百分比與數值的相鄰關係；字型缺 tnum 時以數值欄寬和測試調整。密表在窄版使用局部捲動與可識別列欄；腳註維持標記、內容和回返。字族可用性與地域字形均待實機驗證。
