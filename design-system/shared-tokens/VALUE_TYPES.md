# 語意值型別

`STATIC_LEXICAL_VALIDATION` 核對以下限定文法、數值範圍及語意不變式。驗證器先依型別固定支援單位，再由角色選取子集。缺失、重複鍵、非法單位與非有限 JSON 數值會報錯。

| 型別 | 限定文法 |
|---|---|
| COLOR | 六位不透明 sRGB 十六進位 `#RRGGBB`。 |
| LENGTH | 非負 ASCII 十進位，單位可選 `px`、`rem`、`ch`、`ic`。`border.focus` 另要求正寬度。 |
| DURATION | 非負 ASCII 十進位，單位可選 `ms`、`s`。`motion.duration.reduced` 須為獨立的字面 `0ms`。 |
| EASING | `linear`、`ease`、`ease-in`、`ease-out`、`ease-in-out`。 |
| FONT_FAMILY | 逗號分隔的字族堆疊，支援識別詞、多詞名稱或引號名稱。引號內可有逗號。限定文法拒絕跳脫及 C0／C1 控制字元（含 CR、LF、DEL）。 |
| TYPOGRAPHY_OBJECT | 恰含 `size`、`lineHeight`、`weight`。行高是正的有限無單位 JSON 數字，字重是 1–1000 的 JSON 整數。大小依下節驗證。 |
| NUMBER／INTEGER | 有限 JSON 數字、正 JSON 整數。布林和字串數字不接受。 |
| PERCENTAGE | 0%–100% 的非負 ASCII 十進位。百分比的參照區域由角色定義。 |
| SHADOW | 一層 x/y 偏移、非負模糊量與 `rgb(R G B / A%)`。單位可選 `px`、`rem`，可用無單位 `0`；偏移可負。三色頻為 0–255 的 ASCII 整數，alpha 0–100%。 |
| GRADIENT | `radial-gradient(ellipse, rgb(R G B / A%), transparent N%)`，色頻和 alpha 同上，`N` 為 0–100。 |

## 字體大小的兩種形態

- `RESOLVED_CSS_LENGTH` 可用正 `px` 或 `rem`。限定 `clamp()` 要求同單位、正且按序的上下限，以及正 `vw` 偏好值。靜態驗證保留原表達式。
- `DESIGN_RANGE` 限 `typography.heading.slide`。`size` 為 `{"kind":"DESIGN_RANGE","min":"2.75rem","max":"4rem"}`。兩端必須是合法正長度、同單位且 `min ≤ max`，不接受多餘欄位。`lineHeight` 及 `weight` 留在原字體物件。CSS 尺寸輸出入口遇到設計範圍回報 `PRESENTATION_SIZE_REQUIRED`。

Phase 3F.4 Presentation Contract 依輸出尺寸、內容安全區、語系與字形、標題長度、換行及分頁政策選出實際字級。CP05 的字串原值保存在[移轉登錄](../../research/phase-3f/TOKEN_MIGRATION_REGISTER.md)。

`BROWSER_CSS_VALIDATION` 須由目標瀏覽器確認實際宣告及算出值。`RUNTIME_RENDER_VALIDATION` 須確認字形、縮放、溢出、宿主、可見焦點、對比與狀態行為。現行驗證範圍為靜態契約，矩陣維持 `RUNTIME_UNVERIFIED`。
