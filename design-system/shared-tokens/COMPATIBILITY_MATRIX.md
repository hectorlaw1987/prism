# 七風格語意相容矩陣

由 [COMPATIBILITY_MATRIX.json](COMPATIBILITY_MATRIX.json) 同步產生。各原生格顯示明暗共用型別，或「明色／暗色」的型別。

- 原生角色已核對 schema、參照及限定型別。JSON 各列另列正焦點寬度、減少動態、場景／tooltip 組別及風格擴充檢查的適用範圍。
- S01 的 `DESIGN_RANGE` 已通過設計輸入驗證。Phase 3F.4 須決定實際 CSS 尺寸。
- 各格保留 `RUNTIME_UNVERIFIED`。歷史移轉只作用於 S01 明色，選用缺值按核准備援或省略。

| 語意 ID | 分類 | S01 | S02 | S03 | S04 | S05 | S06 | S07 | 移轉／備援／呈現依賴 |
|---|---|---|---|---|---|---|---|---|---|
| `border.default` | REQUIRED | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `border.focus` | REQUIRED | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `breakpoint.compact` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `breakpoint.wide` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `color.accent.onLight` | DEPRECATED_MIGRATION | 明色 COLOR／—（移轉） | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | 明色 → `color.accent.primary` |
| `color.accent.primary` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.action.primary.active` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.action.primary.fill` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.action.primary.hover` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.action.primary.text` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.action.secondary.active` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.action.secondary.fill` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.action.secondary.hover` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.background.light` | DEPRECATED_MIGRATION | 明色 COLOR／—（移轉） | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | 明色 → `color.background.primary` |
| `color.background.primary` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.border.control` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.border.subtle` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.chart.grid` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.chart.highlight` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | COLOR | 省略 | — |
| `color.chart.reference` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.chart.series.primary` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | COLOR | 省略 | — |
| `color.chart.series.secondary` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | COLOR | 省略 | — |
| `color.chart.surface` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.chart.text` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.chart.uncertaintyEdge` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | COLOR | 省略 | — |
| `color.focus.indicator` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.scene.safe` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | COLOR | — |
| `color.scene.text` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | COLOR | — |
| `color.semantic.information` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.semantic.negative` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.semantic.positive` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.semantic.warning` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.state.disabled.fill` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.state.disabled.text` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.state.selected.fill` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.surface.elevated` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.surface.light` | DEPRECATED_MIGRATION | 明色 COLOR／—（移轉） | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | 明色 → `color.surface.primary` |
| `color.surface.primary` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.text.onLight` | DEPRECATED_MIGRATION | 明色 COLOR／—（移轉） | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | 明色 → `color.text.primary` |
| `color.text.primary` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.text.secondary` | REQUIRED | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.tooltip.border` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.tooltip.surface` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `color.tooltip.text` | OPTIONAL | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | COLOR | — |
| `glow.ambient` | OPTIONAL | GRADIENT | GRADIENT | GRADIENT | 省略 | 省略 | 省略 | 省略 | — |
| `layout.contentMax` | REQUIRED | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `layout.desktopColumns` | OPTIONAL | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | — |
| `layout.matrixMin` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | LENGTH | 省略 | 省略 | — |
| `layout.mobileColumns` | OPTIONAL | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | — |
| `layout.noteMax` | STYLE_EXTENSION | 省略 | 省略 | 省略 | LENGTH | 省略 | 省略 | 省略 | — |
| `layout.plotMin` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | LENGTH | 省略 | — |
| `layout.proseMax` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `layout.proseMaxCJK` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `layout.sceneGap` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | LENGTH | — |
| `layout.sceneSafe` | STYLE_EXTENSION | 省略 | 省略 | 省略 | 省略 | 省略 | 省略 | PERCENTAGE | — |
| `layout.slideSafe` | OPTIONAL | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE | PERCENTAGE | — |
| `layout.tabletColumns` | OPTIONAL | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | INTEGER | — |
| `motion.duration.entrance` | OPTIONAL | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | — |
| `motion.duration.fast` | OPTIONAL | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | — |
| `motion.duration.reduced` | REQUIRED | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | — |
| `motion.duration.standard` | OPTIONAL | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | DURATION | — |
| `motion.easing.exit` | OPTIONAL | EASING | EASING | EASING | EASING | EASING | EASING | EASING | — |
| `radius.control` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `radius.panel` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `shadow.overlay` | OPTIONAL | SHADOW | SHADOW | SHADOW | 省略 | 省略 | 省略 | 省略 | — |
| `sizing.control` | REQUIRED | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `sizing.targetPreferred` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `spacing.block` | REQUIRED | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `spacing.inline` | REQUIRED | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `spacing.micro` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `spacing.panel` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `spacing.section` | OPTIONAL | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | LENGTH | — |
| `typography.body` | REQUIRED | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | — |
| `typography.caption` | REQUIRED | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | — |
| `typography.family.display` | STYLE_EXTENSION | 省略 | FONT_FAMILY | 省略 | 省略 | 省略 | 省略 | 省略 | — |
| `typography.family.interface` | OPTIONAL | 省略 | 省略 | 省略 | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | 限同風格的拉丁介面標籤 → `typography.family.latin` |
| `typography.family.ja` | REQUIRED | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | — |
| `typography.family.ko` | REQUIRED | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | — |
| `typography.family.latin` | REQUIRED | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | — |
| `typography.family.numeric` | REQUIRED | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | — |
| `typography.family.zhHans` | REQUIRED | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | — |
| `typography.family.zhHant` | REQUIRED | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | — |
| `typography.family.zhHantHK` | REQUIRED | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | FONT_FAMILY | — |
| `typography.heading.hero` | OPTIONAL | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | — |
| `typography.heading.scroll` | OPTIONAL | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | — |
| `typography.heading.section` | REQUIRED | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | — |
| `typography.heading.slide` | OPTIONAL | TYPOGRAPHY_OBJECT · DESIGN_RANGE | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | TYPOGRAPHY_OBJECT | S01 字級選擇待 Phase 3F.4 |
