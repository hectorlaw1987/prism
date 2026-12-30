# 輸出驗證

先執行 `python3 "$PRISM_ROOT/.agents/skills/prism/scripts/check_deck.py" "$OUTPUT_DIR"`，核對成品結構、連結及本機資源。圖表讀值、金融假設、來源真確性及可讀性要核對實際頁面，結構檢查的通過只代表靜態檢查。

直接以 `file://` 開啟 `index.html`。有 Chrome 或同級瀏覽器時，核對每頁內容、16:9、窄版重排、鍵盤、點擊、焦點、明暗、減少動態、無 JavaScript、全部頁面列印和控制台。將窄版重排限定於螢幕媒體。檢查實際 PDF 頁數及每頁頁碼，避免列印時交疊手機斷點或把一頁拆成兩頁。逐頁檢查數字、分母、比較基準、限定和資料狀態。只報告確實測過的行為。截圖可放本機忽略的 `evidence/`。

在本 PRISM 儲存庫變更技能、範例或輸出整合時，另跑兩個既有驗證器：

```sh
python3 -B scripts/validate_shared_tokens.py --test --check-snapshots
python3 -B scripts/validate_shared_components.py --test --check-snapshots
```
