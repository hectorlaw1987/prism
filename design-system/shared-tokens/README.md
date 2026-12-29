# Phase 3F.1 共用 token 契約

以 CP05 的七套 schema v2 為基線。Phase 3F.1.1 加固靜態驗證，並完成 S01 投影片字體與 S04–S06 減少動態的最小移轉。各風格保留自己的 primitive 命名空間。

依[治理與按需載入](../../governance/CONTEXT_LOADING_PROTOCOL.md)先讀[語意契約](SEMANTIC_CONTRACT.md)與[相容矩陣](COMPATIBILITY_MATRIX.md)，按任務讀取[型別](VALUE_TYPES.md)、[解析](RESOLUTION_CONTRACT.md)及[備援](FALLBACK_POLICY.md)。逐來源追溯見[機器盤點](../../research/phase-3f/TOKEN_INVENTORY.json)。

從儲存庫根目錄執行以下命令。驗證器使用 Python 3.9+ 標準庫；歷史及回歸檢查讀取本機 Git 物件。

```sh
python3 scripts/validate_shared_tokens.py --test --check-snapshots
```

現行嚴格驗證預期回傳 `0`。歷史模式及完整命令見[驗證規格](VALIDATION_SPEC.md)。四項移轉的前後值與後續呈現依賴見[移轉登錄](../../research/phase-3f/TOKEN_MIGRATION_REGISTER.md)。
