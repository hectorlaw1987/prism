# Revolut 互動紀錄

只記錄安全檢查頁的一筆 focusin，該事件不列入產品證據。第一方轉帳及方案介紹屬 DOCUMENTED，產品互動屬 UNVERIFIED。

| 探測 | 記錄範圍 |
|---|---|
| 指標懸停 | 前後 computed 前景、背景、transform 與宣告時序；原始紀錄有 selector 作用範圍限制。未完成產品懸停。 |
| Tab | 初始與完成的 activeElement、標籤與時鐘。單一步驟未涵蓋鍵盤路徑。 |
| Wheel | 起始、途中、終止的 scrollY 與執行紀錄。 [畫面](EVIDENCE_INDEX.md#bf02-c01-scroll)。 |
| 減少動態 | 模擬媒體偏好後另行捲動；不同起點限制因果推論。 |

[原始事件及時鐘](measurements/BF02-C01-INTERACTION.json)。CSS 宣告時序和事件 elapsedTime 分開。觸控等價、完整焦點順序及逐幀終態待查。所有操作只針對限制畫面的被動觀察。
