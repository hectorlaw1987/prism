# 字體、數值與語言

**PROPOSED**。以下為 PRISM 研究規格。

| 語言 | 對應 token | 備援順序 |
|---|---|---|
| en | typography.family.latin | system-ui, Aptos, sans-serif |
| zh-Hant | typography.family.zhHant | Noto Sans TC, PingFang TC, Microsoft JhengHei, sans-serif |
| zh-Hant-HK | typography.family.zhHantHK | PingFang HK, Noto Sans HK, Noto Sans TC, Microsoft JhengHei, sans-serif |
| zh-Hans | typography.family.zhHans | Noto Sans SC, PingFang SC, Microsoft YaHei, sans-serif |
| ja | typography.family.ja | Noto Sans JP, Hiragino Sans, Yu Gothic, Meiryo, sans-serif |
| ko | typography.family.ko | Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, sans-serif |

正文採無襯線 1rem／1.54；標題以字重與版區顯示結論層級，細項用可掃讀標籤。 字幕與註腳以 0.875rem／1.5 為提案起點，資料來源用次文色。正文以 72ch／42ic 為上限；ic 不可用時用同一欄寬換算，並測不同字族實際行長。長繁中標題允許增加行數，混合中文字詞與英文基金代碼應依語言斷行。宣告文件與局部 lang，保留香港、繁中、簡中、日韓優先順序。數字欄採 tnum、右齊並對齊小數位，保留負號、貨幣及百分比與數值的相鄰關係；字型缺 tnum 時以數值欄寬和測試調整。密表在窄版使用局部捲動與可識別列欄；腳註維持標記、內容和回返。字族可用性與地域字形均待實機驗證。
