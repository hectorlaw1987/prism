# Phase 3F.1.1 驗證規格

從儲存庫根目錄執行。驗證器唯讀，診斷輸出至 stderr，盤點輸出至 stdout。

| 命令參數 | 來源與預期結果 |
|---|---|
| `--test --check-snapshots` | 現行嚴格路徑，回傳 `0`。核對 inventory、JSON 矩陣與產生的 Markdown，執行 52 個負向案例及正向檢查。 |
| `--historical-cp05` | 直接讀取釘選的 CP05 七個 Git blob，重現四項缺口、八格，回傳 `1`。 |
| `--historical-cp05 --accept-cp05-gaps` | 直接讀取同一批 Git blob，要求例外完全吻合，回傳 `0`。 |
| `--accept-cp05-gaps` | 比對目前工作樹的七份 token 檔與 CP05，移轉後因此回傳 `1`（`CP05_SOURCE_DRIFT`）。 |
| `--historical-cp05 --source-root PATH --accept-cp05-gaps` | 指定歷史來源時，七份檔案須逐位元組等同 CP05。任一漂移回傳 `1`。 |

釘選提交為 `e794e1bb4702c0ce5c0aa31787634cd6c9e7d389`。歷史路徑關閉 Git replacement objects，固定七個路徑並驗證 Git blob。`--accept-cp05-gaps` 明確選擇歷史路徑，現行嚴格驗證使用獨立入口。歷史資料與現行 `--check-snapshots`、`--test` 或 Markdown 產生分開執行。改寫現行快照無法替代 Git blob。缺少釘選 Git 物件時回傳 `CP05_OBJECT_UNAVAILABLE`。

每筆歷史例外保存提交、來源、風格、角色、主題、錯誤碼、primitive ID 和原完整值。S01 項目含 `size`、`lineHeight`、`weight`。S04–S06 明暗各自記錄與 entrance 明暗的耦合。歷史 `--emit inventory` 可重建全量基線與缺口明細。

```sh
python3 scripts/validate_shared_tokens.py --emit inventory > research/phase-3f/TOKEN_INVENTORY.json
python3 scripts/validate_shared_tokens.py --emit matrix > design-system/shared-tokens/COMPATIBILITY_MATRIX.json
python3 scripts/validate_shared_tokens.py --emit matrix-markdown > design-system/shared-tokens/COMPATIBILITY_MATRIX.md
python3 scripts/validate_shared_tokens.py --test --check-snapshots
```

現行檢查涵蓋 JSON 結構與重複鍵、明暗映射、三層參照、元件別名循環、角色型別與單位、必需焦點寬度、零時長及突變、場景色配對、tooltip 槽及核准實底、風格擴充範圍、備援與四筆歷史映射。機器盤點逐風格保留減少動態的變異結果。回歸案例逐項比對預期錯誤碼。 [固定案例](../../scripts/fixtures/shared_tokens_negative.json)

瀏覽器 CSS 接納、實際尺寸和字形、實際宿主、動態及多層合成、鍵盤與讀屏另行驗證。
