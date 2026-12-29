# Phase 3F.1 Token 審計

| 風格 | Primitive | Semantic | Component | 完整元件別名 | 歷史移轉 |
|---|---:|---:|---:|---:|---:|
| S01 | 73 | 70 | 37 | 12 | 4 |
| S02 | 73 | 71 | 39 | 12 | 0 |
| S03 | 70 | 70 | 39 | 12 | 0 |
| S04 | 81 | 70 | 39 | 9 | 0 |
| S05 | 81 | 70 | 39 | 9 | 0 |
| S06 | 89 | 74 | 39 | 9 | 0 |
| S07 | 85 | 73 | 39 | 9 | 0 |
| 合計 | **552** | **498** | **271** | **72** | **4** |

三層共 **1,321** 個定義，歷史移轉另計。68 個共用語意 ID、83 個聯集角色、15 個非全風格角色及 62 種跨風格重複值均重現。機器盤點保留每個來源路徑、來源 ID、JSON 指標、原始值和分類；主題參照、別名、元件消費者及移轉可反查。 [機器盤點](TOKEN_INVENTORY.json)

## 相容性差異

- **S01 字體大小型別**。`typography.heading.slide` 的 `size` 是 `2.75–4rem`，需呈現策略才能選值。兩主題均為同一歷史範圍，不符合共用可解析大小。保留原值與 16:9 用途。 [S01 token](../../design-system/styles/S01-precision-tech/DESIGN_TOKENS.json)
- **S04／S05／S06 別名語意**。`motion.duration.reduced` 在兩主題均讀取 `motion.duration.entrance`。目前皆是 `0ms`，改入口為 `999ms` 時兩主題同變。S01／S02／S03／S07 對入口、標準及快速時長均保持獨立。 [共用移轉計劃](../../design-system/shared-tokens/MIGRATION_PLAN.md)
- **歧義 ID**。`sizing.control` 是名義外觀尺度，`sizing.targetPreferred` 是偏好操作面積。相同像素也不能互換。`layout.slideSafe` 表示投影片版區，`layout.sceneSafe` 表示場景裁切用幾何區。`color.scene.safe` 另屬只配 `scene.text` 的 S07 實底角色。
- **值不同、語意相容**。`breakpoint.compact` 有 px 及 rem 值，`spacing.panel` 亦有兩種單位。型別驗證接受角色規範中的單位，值保留來源，不做互換。共用 `typography.family.latin` 可以是襯線或無襯線堆疊。
- **功能缺口**。15 個非全風格角色按能力省略或局部擴充。S01 缺兩個 input 錯誤狀態；S01–S03 的三個互動 input 別名缺 `hint`。此為元件相容性差異，不是 token 參照遺失。

## 重複值

62 組 VALUE_EQUAL 中按跨風格成員配對計算，370 組配對的角色集合及型別相同，46 組只屬巧合相等，15 組具不相容的時長耦合或型別語意。配對數與值群組數各自計算。標記相同語意僅供後續評估；以 S03 的 `8px` 間距及半徑共用、或 S04–S06 的 `0ms` 耦合為例，直接按值去重會混同用途。七風格保持各自命名空間。

未發現錯層、未解析參照或元件別名循環。所有記錄的源值都靜態可解析至 primitive，四項語意缺口獨立列出。實際選取與焦點、字形及對比合成須另外驗證。

## Phase 3F.1.1 盤點對賬

以上為 CP05 歷史盤點。現行增加 S04、S05、S06 各一個本地 reduced primitive，primitive 由 552 增至 555，總定義由 1,321 增至 1,324。S01 只替換一個字體欄位的表達。Semantic 498、component 271、別名 72、展開槽 797、移轉 4 全部重現。`spacing.micro` 改為選用，角色分類為 39 必需、32 選用、12 擴充。跨風格重複值 62 組，配對為 388 用途相符、46 偶然同值、18 不相容。 [現行機器盤點](TOKEN_INVENTORY.json) · [完整對賬](PHASE_3F1_REMEDIATION_REPORT.md)
