# 共用語意 ID 契約

[SEMANTIC_ROLES.json](SEMANTIC_ROLES.json) 是本輪規格的完整清單。每條含 canonical ID、用途、型別、單位、可用主題、適用情境與模式、分類、預設及缺值行為、核准備援、原風格路徑與相容性備註。所有本輪決策沿用 [schema v2 治理](../../governance/TOKEN_ARCHITECTURE.md) 的三層分離。

| 分類 | 數量 | 採納準則 |
|---|---:|---|
| REQUIRED | 39 | 可跨風格交付的基礎頁面、閱讀、金融圖、操作辨識、兩主題及減少動態。兩主題都須具備合型的同風格原生值。 |
| OPTIONAL | 32 | 由內容、裝飾、呈現模式或控件功能觸發。啟用者提供該功能全部必要角色；缺值按核准備援或省略該功能。 |
| STYLE_EXTENSION | 12 | 具名風格的專用排版、圖表或場景語言。只在對應能力啟用，其他風格不隱式採用。 |
| DEPRECATED_MIGRATION | 4 | S01 歷史主題別名，僅具明確風格和主題的遷移入口可用。另計於 83 個現行 ID 之外。 |

68 個共同出現 ID 中有 29 個仍為選用，例如影響模式的標題、格線、tooltip、動態曲線及視窗斷點。核准主題值維持來源風格的色板、字族及尺度。相同語意可以共享契約，值不必相同。

圖表顏色不得換掉資料的狀態、基準或標記意義。風格切換不改焦點、選取、錯誤及停用的意義，亦不改金融口徑、結論旁的重大限定或 DOM 閱讀順序。元件同時使用的前景、背景、線條及焦點必須在各自核准宿主上另驗。

`spacing.micro` 歸為選用。現行 v2 元件無專屬消費者，具名微間距只在局部版型需要時採用。`color.chart.reference` 仍為基本圖框角色，七風格的 `chartContainer.default.marker` 均有綁定。實際呈現按有意義的零點、具名基準線或參考水準決定。

## 15 個非全風格角色

| 類別 | 非全風格角色 | 作用及省略後的途徑 |
|---|---|---|
| 裝飾 | `shadow.overlay`、`glow.ambient`（S01–S03） | 可在各模式的浮層或氛圍區使用。省略裝飾，仍維持輪廓、內容及焦點。 |
| 字體 | `typography.family.interface`（S04–S07）、`typography.family.display`（S02） | 專用介面或品牌標題。介面備援限拉丁標籤，其他語系保留依 locale 宣告的堆疊。 |
| 版型 | `layout.noteMax`（S04）、`layout.matrixMin`（S05）、`layout.plotMin`（S06）、`layout.sceneGap`、`layout.sceneSafe`（S07） | 旁註與矩陣主要服務捲動及報告，其餘依實際模式使用。省略對應局部佈局，保留主流順序、可查比較與資料等價。 |
| 圖表 | `color.chart.series.primary`、`color.chart.series.secondary`、`color.chart.highlight`、`color.chart.uncertaintyEdge`（S06） | 有分析圖才使用。各風格保留自己的資料圖編碼。省略專色時保留直標、點形、區間文字等語意。 |
| 場景 | `color.scene.text`、`color.scene.safe`（S07） | 有可讀場景文字才成對啟用。省略時文字移到已核准的閱讀區，金融限定仍在原主張同場。 |

這 15 個非全風格角色在現行 schema v2 元件槽內均無直接綁定。它們目前由各風格的版型與圖表規格取用。機器矩陣以 `componentConsumers` 保留空清單及實際綁定，便於 Phase 3F.2 對接，避免把預想元件用途誤當既有綁定。

## 靜態能力範圍

- 12 個專用角色的 `allowedStyles` 逐項檢查。S06 的四個專色供分析圖使用，可依圖型省略。省略色彩仍要保留系列身分、資料狀態、缺值與已知零值的區別、具名不確定性和非色彩線索。
- S07 的 `color.scene.safe` 和 `color.scene.text` 須一同出現或一同省略。兩者限場景配對，既有元件的任何有效槽位（含別名）都不可使用場景色。圖表、金融資料、控件及焦點沿用其核准宿主。只核對既定不透明配對，固定合成特例仍限其已核准底色。
- Tooltip 色需完整提供 text、surface、border，或整組省略。存在 `tooltip.default` 就必須解析到相應 `fg`、`bg`、`border`；同主題比較文字對實底、邊界對內底及三種核准外底（基本背景、基本及提升表面）。實際外宿主與提示互動另行驗收。
- 陰影及氛圍光保留獨立省略途徑；圖表專色可獨立省略。其他功能的元件槽、狀態組合及資料等價行為按後續契約驗證。
