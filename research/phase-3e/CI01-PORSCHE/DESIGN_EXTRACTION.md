# 新量測擷取

MEASURED 指指定候選元素的 computed CSS 或外框。實際字形、影格動畫、合成及選擇器代表性需另核對。

- [CI01-C01-D](measurements/CI01-C01-D.json)：主標 55.824px；首屏以下候選圖片外框寬 649 CSS px（y≈3903.6 CSS px）。

- [CI01-C01-T](measurements/CI01-C01-T.json)：主標 45.7984px；首屏以下候選圖片外框寬 525.546875 CSS px（y≈3260.5 CSS px）。

- [CI01-C01-M](measurements/CI01-C01-M.json)：主標 30.519px；首屏以下候選圖片外框寬 331.125 CSS px（y≈2758.3 CSS px）。

- [CI01-C02-D](measurements/CI01-C02-D.json)：主標 NOT_AVAILABLE；影像外框寬 1288 CSS px。

- [CI01-C02-T](measurements/CI01-C02-T.json)：主標 NOT_AVAILABLE；影像外框寬 952 CSS px。

- [CI01-C02-M](measurements/CI01-C02-M.json)：主標 NOT_AVAILABLE；影像外框寬 318 CSS px。

- [CI01-C03-D](measurements/CI01-C03-D.json)：主標 41px；影像外框寬 878.489013671875 CSS px。

- [CI01-C03-T](measurements/CI01-C03-T.json)：主標 41px；影像外框寬 587.2945556640625 CSS px。

- [CI01-C03-M](measurements/CI01-C03-M.json)：主標 28px；影像外框寬 385 CSS px。

**CI01-C01 解讀更正**。原始 JSON 的 `hero` 欄為 `main picture img` 候選 selector，三組座標均在首屏以下，未證實為首屏主視覺的裁切或外框。原始 selector、座標、尺寸與 JSON 保留。CI01-C02 主標仍為 NOT_AVAILABLE。普通桌面捲動只支持位置及前後內容，時序、播放、可中斷性及減少動態仍未驗。
