# 字體、數字與地域

| 模式 | 語意主標 | 閱讀安排 |
|---|---|---|
| 16:9 | typography.heading.slide | 長標允許換行或換頁，按投影距離測試。 |
| 捲動 | typography.heading.scroll | 分節維持正文、標籤、圖說層級。 |
| 報告 | typography.heading.hero | 正文以 body，細節以 caption，長標保留資料欄寬。 |

拉丁展示題可用 typography.family.display；正文、軸和數字仍用可掃讀比例字。 在 html 或語言片段設定 lang。en 用 system-ui，zh-Hant 用 Noto Sans TC → PingFang TC → Microsoft JhengHei；zh-Hant-HK 用 PingFang HK → Noto Sans HK → Noto Sans TC；zh-Hans 用 Noto Sans SC → PingFang SC → Microsoft YaHei；ja 用 Noto Sans JP → Hiragino Sans → Yu Gothic；ko 用 Noto Sans KR → Apple SD Gothic Neo → Malgun Gothic。地域字型實際可用性待裝置測試。

CJK 由 0 字距及 40ic 欄寬起測，縮放可縮欄。長繁中、簡中、混排、HK$／百分比／負數，以及 320 CSS px 密表都須檢驗禁則、欄標、單位與 200% 文字縮放。
