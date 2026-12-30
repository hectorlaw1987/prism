# 按需載入

先讀儲存庫 `AGENTS.md`、`governance/PROJECT_CHARTER.md`、`governance/RULE_PRECEDENCE.md` 與 `governance/CONTEXT_LOADING_PROTOCOL.md`。若仍需決定風格，在 `governance/STYLE_REGISTRY.md` 查有關的三行。

| 風格 | 先讀 | 至多先看一份實作 |
|---|---|---|
| S01 | `design-system/styles/S01-precision-tech/RULE_INDEX.md`。按需要讀該風格 `TYPOGRAPHY.md`。標題以核准的 2.75–4rem 為輸入，在桌面 16:9 選有效 CSS 尺寸。窄版重排。 | `examples/mu-vs-sk-hynix/` 的分析格線、等寬數據及共軸比較。 |
| S02 | `design-system/styles/S02-modern-premium/RULE_INDEX.md`。把標題、留白和主視覺按內容安排，讓數據與限定容易掃讀。 | `examples/private-wealth/` 的展示襯線、暖紙與敘事節奏。 |
| S06 | `design-system/styles/S06-visual-intelligence/RULE_INDEX.md`。有圖表再讀該風格 `DATA_VISUAL_LANGUAGE.md` 的相關段落。折線線型保留給資料狀態，系列以點形和直標辨認。 | `examples/voo-vs-rsp/` 的主圖、同尺度與等價表格。 |

資料敘事從 `design-system/data-storytelling/RULE_INDEX.md` 定位。財務、量化及受規管聲稱讀 `DATA_INTEGRITY.md` 的相關條目。只有需要判斷圖型、互動或無障礙時才讀相應段落。

採用特定元件時，從 `design-system/shared-components/COMPONENT_CONTRACT.md`、`HOST_SURFACE_CONTRACT.md` 查該家族和宿主。遇組合、焦點或描述關聯再查 `STATE_COMPOSITION.md`、`ACCESSIBILITY_CONTRACT.md` 的相應段落。需要檢查 token 解析時查看共享 token 的 `RESOLUTION_CONTRACT.md`。

用 `rg` 或行號定位所需內容。規則索引不足時才查引用的 `DESIGN_RULES.md` 片段，研究證據只用於解決具體事實或規則爭議。可直接拷貝或執行資源，無須把完整程式、所有風格或整份資料清單讀入上下文。
