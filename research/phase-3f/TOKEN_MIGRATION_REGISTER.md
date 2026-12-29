# Phase 3F.1.1 Token 移轉登錄

歷史來源為釘選 CP05 `e794e1bb4702c0ce5c0aa31787634cd6c9e7d389`。使用 `python3 scripts/validate_shared_tokens.py --historical-cp05 --accept-cp05-gaps --emit inventory` 可直接從不可變 Git 物件重建 1,321 筆原定義及八個主題格。現行機器盤點記錄移轉後的完整定義。 [現行盤點](TOKEN_INVENTORY.json)

| 來源 | 角色及主題 | CP05 | Phase 3F.1.1 | 驗證及門檻 |
|---|---|---|---|---|
| [S01 DESIGN_TOKENS.json](../../design-system/styles/S01-precision-tech/DESIGN_TOKENS.json) | `typography.heading.slide`，light、dark | 指向 `typography.heading.slide`，原物件 `{"size":"2.75–4rem","lineHeight":1.2,"weight":650}`。 | 同一 primitive 及兩主題參照，完整值 `{"size":{"kind":"DESIGN_RANGE","min":"2.75rem","max":"4rem"},"lineHeight":1.2,"weight":650}`。 | 範圍驗證通過，直接轉 CSS 會回報 `PRESENTATION_SIZE_REQUIRED`。F1-05、12、13、18。 |
| [S04 DESIGN_TOKENS.json](../../design-system/styles/S04-intelligent-editorial/DESIGN_TOKENS.json) | `motion.duration.reduced`，light、dark | 指向 `motion.duration.entrance` = `0ms`，與 entrance 明暗均耦合。 | 兩主題指向新增的本地 `motion.duration.reduced` = `0ms`。 | 三類時長各改明暗，六情境的十二個 reduced 結果保持 `0ms`。F1-11、13。 |
| [S05 DESIGN_TOKENS.json](../../design-system/styles/S05-strategic-intelligence/DESIGN_TOKENS.json) | `motion.duration.reduced`，light、dark | 指向 `motion.duration.entrance` = `0ms`，與 entrance 明暗均耦合。 | 兩主題指向新增的本地 `motion.duration.reduced` = `0ms`。 | 六情境、十二結果均為 `0ms`。F1-11、13。 |
| [S06 DESIGN_TOKENS.json](../../design-system/styles/S06-visual-intelligence/DESIGN_TOKENS.json) | `motion.duration.reduced`，light、dark | 指向 `motion.duration.entrance` = `0ms`，與 entrance 明暗均耦合。 | 兩主題指向新增的本地 `motion.duration.reduced` = `0ms`。 | 六情境、十二結果均為 `0ms`。F1-11、13。 |

S04–S06 的 entrance、standard、fast 原始值與主題參照完整保留，另以 Git 舊值對賬其他定義。所有元件綁定未變。S01 `DESIGN_RANGE` 仍依 Phase 3F.4 的輸出尺寸、安全區、語系與字形、標題長度及換行、分頁政策選值。 [最小移轉計劃](../../design-system/shared-tokens/MIGRATION_PLAN.md)
