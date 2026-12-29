# CP05 相容缺口與移轉

Phase 3F.1.1 已依擁有人授權完成下列最小資料移轉。精確的歷史原值與結果見[移轉登錄](../../research/phase-3f/TOKEN_MIGRATION_REGISTER.md)。

| 風格與角色 | CP05 原狀 | 現況與驗收 |
|---|---|---|
| S01 `typography.heading.slide` | 明暗引用同一 primitive。大小 `2.75–4rem`，行高 1.2、字重 650。 | `size` 改為有型別的 `DESIGN_RANGE`，保留上下限和兩主題參照。Phase 3F.4 負責選值。 |
| S04、S05、S06 `motion.duration.reduced` | 明暗引用 `motion.duration.entrance`；入場變為 `999ms` 時兩主題一同改變。 | 每風格新增獨立本地零時長 primitive，兩主題改指向它。七套共 42 次變異、84 個結果皆為 `0ms`。 |
| S01 四個歷史色彩 ID | `color.background.light`、`color.surface.light`、`color.text.onLight`、`color.accent.onLight` 僅由明示入口移轉。 | 契約固定核准的目標及明色路徑，拒絕同時改寫來源與目錄，也拒絕原生撞名。 |

## 後續契約依賴

- Phase 3F.2 須定義 S01 的 `input.error`、`input.errorFocusVisible` 及 S01–S03 的 input `hint` 綁定。`messageFg`／`messageBg` 可選，文字錯誤與焦點等功能依元件契約明定。
- `tab.selected + focusVisible`、`dataTable.selected + focusVisible` 保留 selected 槽及標記，再依各風格規格處理焦點。狀態合成、優先序及宿主實務由 Phase 3F.2 處理。
- Tooltip、場景色已核對當前靜態槽、配對及已知不透明實底。外環、錯誤框、tooltip 及場景實際位置、內外宿主、鍵盤與讀屏、混合畫面由整合及實測驗證。
- Phase 3F.4 須用輸出尺寸、內容安全區、語系與字形、標題長度、換行和分頁政策確定 `DESIGN_RANGE` 的實際 CSS 尺寸。
