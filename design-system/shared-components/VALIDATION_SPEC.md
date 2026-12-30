# 靜態驗證

在儲存庫根目錄使用 Python 3.9 以上版本及 Git。兩套驗證共用標準函式庫，會重算並核對快照。

```sh
python3 -B scripts/validate_shared_tokens.py --test --check-snapshots
python3 -B scripts/validate_shared_components.py --test --check-snapshots
```

元件驗證預設檢查 CP07。從 Git 的 CP06 物件推導精確的 11 格獲准來源移轉，同時核對 22 個新增主題配對及原配對。來源與過渡政策獨立於衍生快照。在相同來源根執行共用 token 的現行嚴格驗證。使用 `--source-root` 指定風格來源。搭配 `--cp06-transition` 可核對釘選的原始 CP06、重現 11 個歷史缺口。CP07 快照只對應移轉後的來源。

標準 JSON Schema 定義最終 v2 元件 map 的直接／整組 alias 結構，容許完全省略 tooltip 鍵。Python 驗證器核對完整 Schema 分支、同風格參照與目標、條件能力、狀態必需槽、家族對應的固定宿主、明暗解析與組合保護。過渡鍵缺漏只由釘選 CP06 驗證路徑處理。對比斷言按適用的用途、槽位與候選宿主生成，使用未進位比值並對照核准的主題配對。焦點環查核所宣告的同色實底間隙，實際幾何在 Phase 4 渲染時查核。

保留以 CP06 fixture 來源執行的原有案例，另在最終契約驗證來源漂移、宿主改派、必需槽降級、Schema 分支、旗標正規化、停用焦點及 Tooltip 持續與關閉規則。S06 驗證共用約束與雙系列資料狀態範例一致。`--emit inventory|matrix|inventory-markdown|matrix-markdown` 可將指定快照輸出至 stdout。

鍵盤、觸控、輔助科技、語系字形、窄版溢出、實際相鄰宿主、資料讀序及靜態等價仍待 Phase 4 執行時驗證。
