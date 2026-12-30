# PRISM

PRISM 是可重用的 Codex HTML 簡報技能。儲存庫正式版本 **prism-v1.0.0** 收錄 **PRISM Skill v0.1**。簡報可直接在瀏覽器離線開啟。

| 支援風格 | 適用內容 | 擁有人驗收 |
|---|---|---|
| S01 Precision Tech | 科技研究、密集分析與財務比較 | 已接受，4／5 · [範例](examples/mu-vs-sk-hynix/index.html) |
| S02 Modern Premium | 私人財富、保險與高端客戶簡報 | 已接受，4／5 · [範例](examples/private-wealth/index.html) |
| S06 Visual Intelligence | 圖表主導的量化研究與資料敘事 | 已接受 · [範例](examples/voo-vs-rsp/index.html) |

## 安裝與升級

**專案內**：取得本儲存庫，在 PRISM checkout 啟動 Codex。它會掃描 [.agents/skills/prism](.agents/skills/prism/SKILL.md)。

**跨專案**：先進入本儲存庫根目錄，再把使用者層級技能連結到這份 checkout。若目的地已存在，先核對其歸屬。

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/prism" && test ! -L "$HOME/.agents/skills/prism" &&
  ln -s "$(pwd -P)/.agents/skills/prism" "$HOME/.agents/skills/prism"
```

在目標專案開新的 Codex 工作階段，輸入 `$prism`。保留同一份 checkout，日後在其 `main` 執行 `git pull --ff-only` 即可更新。連結會讀取該 checkout 的最新版。若移動 checkout，將既有 PRISM 連結改指向新的路徑。 [Codex 技能安裝說明](https://learn.chatgpt.com/docs/build-skills)

## 用法

```text
用 $prism 的 S01 做一份五頁繁體中文半導體比較簡報，讀者是投資研究團隊，輸出至 output/semiconductor-brief。
用 $prism 的 S06 做一份六頁英文簡報解讀這份銷售數據，供產品團隊使用。
```

風格與語系可明示，也可由 Codex 依題目選擇。支援英文、繁體中文和簡體中文。預設在啟動任務的工作目錄建立新的 `output/<主題>/`，提供位置時依指示。開啟輸出中的 `index.html` 即可使用。建議使用 Chrome。其他瀏覽器、真機觸控和輔具仍待覆蓋。

S03、S04、S05、S07 的實作與 PRISM／直接 AI 產出 HTML 的實務 A/B 比較均列入後續工作。 [路線圖](ROADMAP.md) · [CP07 靜態驗收](research/phase-3f/PHASE_3F2_AUDIT_REPORT.md) · [專案章程](governance/PROJECT_CHARTER.md) · [研究總結](research/phase-3a/SYNTHESIS.md)

研究截圖是本機查核資料，受各來源的權利條件約束。來源及雜湊見[證據清單](research/phase-3a/EVIDENCE_MANIFEST.json)。
