# S01 明暗模式色彩配對

以下為設計提案。前景與背景欄省略共同的 `color.` 前綴。這些是同主題的核准使用範圍。操作強調色及資料／狀態色按用途分槽。亮色模式的警示前景使用較深的 `semantic.warning`。主按鈕用 `action.primary.text`，暗色的青藍填色搭配冷石墨前景。舊淺黃／白底 1.42:1、淺字／青藍 1.60:1 組合不在核准範圍。

## 計算與使用條件

將 8-bit sRGB 轉為 0–1。分量 ≤0.04045 時除以 12.92，否則取 ((c+0.055)/1.055)^2.4。線性分量以 0.2126、0.7152、0.0722 加權，取 (較亮 L+0.05)/(較暗 L+0.05)。結果採未進位值判定，表內比值四捨五入至小數兩位。

依 PRISM 共享無障礙規格，1.4.3 一般字 4.5:1、大字 3:1（至少 18 pt 一般字或 14 pt 粗字）。1.4.11 適用的必要邊界及標記為 3:1。焦點環放在按鈕外側並留透明間距，環的內外相鄰區使用同一已驗證的不透明外表面；若元件落於其他表面需另測。相同對比比值無法證明焦點未被遮蔽。次要格線、裝飾分隔與真正停用的操作不適用相應門檻。只讀欄位仍按一般文字驗收。

工具提示使用不透明表面。氛圍光、浮層陰影的像素合成取決於座標和底色，跨透明背景或光效下的文字、焦點及必要邊界為 **UNVERIFIED**，不得用於承載必要資訊。若需在光效上閱讀，先加入核准的不透明表面。畫面截圖不能代替最終元件驗證。

[共用無障礙規格](../../data-storytelling/ACCESSIBILITY.md) · [元件狀態](COMPONENT_PATTERNS.md)。

| 主題 | 前景 token | 背景 token | 用途 | 對比 | 準則 | 判定 |
|---|---|---|---|---|---:|---|---|
| light | `text.primary` | `background.primary` | 文字 | 14.28:1 | 1.4.3 | PASS |
| light | `text.secondary` | `background.primary` | 文字 | 6.63:1 | 1.4.3 | PASS |
| light | `accent.primary` | `background.primary` | 文字 | 6.17:1 | 1.4.3 | PASS |
| light | `text.primary` | `background.primary` | 大型標題 | 14.28:1 | 1.4.3 大字 | PASS |
| light | `focus.indicator` | `background.primary` | 外側焦點環 | 6.17:1 | 1.4.11 | PASS |
| light | `border.subtle` | `background.primary` | 裝飾分隔 | 1.39:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| light | `text.primary` | `surface.primary` | 文字、input.default、dataTable.default、dataTable.focusVisible | 15.48:1 | 1.4.3 | PASS |
| light | `text.secondary` | `surface.primary` | 文字、input.default 輔助文字 | 7.18:1 | 1.4.3 | PASS |
| light | `accent.primary` | `surface.primary` | 文字、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 6.69:1 | 1.4.3 | PASS |
| light | `text.primary` | `surface.primary` | 大型標題 | 15.48:1 | 1.4.3 大字 | PASS |
| light | `focus.indicator` | `surface.primary` | 外側焦點環 | 6.69:1 | 1.4.11 | PASS |
| light | `border.subtle` | `surface.primary` | 裝飾分隔、dataTable.default 裝飾分隔 | 1.51:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| light | `text.primary` | `surface.elevated` | 文字、card.default | 15.48:1 | 1.4.3 | PASS |
| light | `text.secondary` | `surface.elevated` | 文字、badge.default | 7.18:1 | 1.4.3 | PASS |
| light | `accent.primary` | `surface.elevated` | 文字 | 6.69:1 | 1.4.3 | PASS |
| light | `text.primary` | `surface.elevated` | 大型標題 | 15.48:1 | 1.4.3 大字 | PASS |
| light | `focus.indicator` | `surface.elevated` | 外側焦點環 | 6.69:1 | 1.4.11 | PASS |
| light | `border.subtle` | `surface.elevated` | 裝飾分隔、card.default 裝飾分隔 | 1.51:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| light | `action.primary.text` | `action.primary.fill` | primaryButton.default、primaryButton.focusVisible | 6.69:1 | 1.4.3 | PASS |
| light | `action.primary.fill` | `background.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 6.17:1 | 1.4.11 | PASS |
| light | `action.primary.fill` | `surface.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 6.69:1 | 1.4.11 | PASS |
| light | `action.primary.fill` | `surface.elevated` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 6.69:1 | 1.4.11 | PASS |
| light | `action.primary.text` | `action.primary.hover` | primaryButton.hover | 8.31:1 | 1.4.3 | PASS |
| light | `action.primary.hover` | `background.primary` | primaryButton.hover 按鈕輪廓 | 7.67:1 | 1.4.11 | PASS |
| light | `action.primary.hover` | `surface.primary` | primaryButton.hover 按鈕輪廓 | 8.31:1 | 1.4.11 | PASS |
| light | `action.primary.hover` | `surface.elevated` | primaryButton.hover 按鈕輪廓 | 8.31:1 | 1.4.11 | PASS |
| light | `action.primary.text` | `action.primary.active` | primaryButton.active | 10.60:1 | 1.4.3 | PASS |
| light | `action.primary.active` | `background.primary` | primaryButton.active 按鈕輪廓 | 9.78:1 | 1.4.11 | PASS |
| light | `action.primary.active` | `surface.primary` | primaryButton.active 按鈕輪廓 | 10.60:1 | 1.4.11 | PASS |
| light | `action.primary.active` | `surface.elevated` | primaryButton.active 按鈕輪廓 | 10.60:1 | 1.4.11 | PASS |
| light | `state.disabled.text` | `state.disabled.fill` | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | 3.95:1 | 1.4.3 停用 | NOT_APPLICABLE |
| light | `text.primary` | `action.secondary.fill` | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 15.48:1 | 1.4.3 | PASS |
| light | `border.control` | `action.secondary.fill` | secondaryButton.default 內側邊界、secondaryButton.focusVisible 內側邊界、input.focusVisible 內側邊界、tab.default 內側邊界、tab.focusVisible 內側邊界 | 4.45:1 | 1.4.11 | PASS |
| light | `border.control` | `background.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 4.11:1 | 1.4.11 | PASS |
| light | `border.control` | `surface.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 內側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 4.45:1 | 1.4.11 | PASS |
| light | `border.control` | `surface.elevated` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 4.45:1 | 1.4.11 | PASS |
| light | `text.primary` | `action.secondary.hover` | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 13.22:1 | 1.4.3 | PASS |
| light | `border.control` | `action.secondary.hover` | secondaryButton.hover 內側邊界、input.hover 內側邊界、tab.hover 內側邊界 | 3.80:1 | 1.4.11 | PASS |
| light | `text.primary` | `action.secondary.active` | secondaryButton.active、input.active、tab.active | 12.45:1 | 1.4.3 | PASS |
| light | `border.control` | `action.secondary.active` | secondaryButton.active 內側邊界、input.active 內側邊界、tab.active 內側邊界 | 3.58:1 | 1.4.11 | PASS |
| light | `text.primary` | `state.selected.fill` | tab.selected、dataTable.selected | 12.45:1 | 1.4.3 | PASS |
| light | `border.control` | `state.selected.fill` | tab.selected 內側邊界 | 3.58:1 | 1.4.11 | PASS |
| light | `focus.indicator` | `state.selected.fill` | tab.selected 必要標記、dataTable.selected 必要標記 | 5.38:1 | 1.4.11 | PASS |
| light | `semantic.positive` | `surface.elevated` | badge.positive | 7.91:1 | 1.4.3 | PASS |
| light | `semantic.warning` | `surface.elevated` | badge.warning | 7.15:1 | 1.4.3 | PASS |
| light | `semantic.negative` | `surface.elevated` | badge.negative | 7.82:1 | 1.4.3 | PASS |
| light | `semantic.information` | `surface.elevated` | badge.information | 6.69:1 | 1.4.3 | PASS |
| light | `tooltip.text` | `tooltip.surface` | tooltip.default | 15.48:1 | 1.4.3 | PASS |
| light | `tooltip.border` | `tooltip.surface` | tooltip.default 內側邊界 | 4.45:1 | 1.4.11 | PASS |
| light | `tooltip.border` | `background.primary` | tooltip.default 外側邊界 | 4.11:1 | 1.4.11 | PASS |
| light | `tooltip.border` | `surface.primary` | tooltip.default 外側邊界 | 4.45:1 | 1.4.11 | PASS |
| light | `tooltip.border` | `surface.elevated` | tooltip.default 外側邊界 | 4.45:1 | 1.4.11 | PASS |
| light | `chart.text` | `chart.surface` | chartContainer.default | 7.18:1 | 1.4.3 | PASS |
| light | `chart.reference` | `chart.surface` | chartContainer.default 必要標記 | 4.45:1 | 1.4.11 | PASS |
| light | `chart.grid` | `chart.surface` | 背景格線 | 1.51:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `text.primary` | `background.primary` | 文字 | 15.97:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `background.primary` | 文字 | 10.34:1 | 1.4.3 | PASS |
| dark | `accent.primary` | `background.primary` | 文字 | 9.95:1 | 1.4.3 | PASS |
| dark | `text.primary` | `background.primary` | 大型標題 | 15.97:1 | 1.4.3 大字 | PASS |
| dark | `focus.indicator` | `background.primary` | 外側焦點環 | 9.95:1 | 1.4.11 | PASS |
| dark | `border.subtle` | `background.primary` | 裝飾分隔 | 1.89:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `text.primary` | `surface.primary` | 文字、input.default、dataTable.default、dataTable.focusVisible | 14.24:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `surface.primary` | 文字、input.default 輔助文字 | 9.22:1 | 1.4.3 | PASS |
| dark | `accent.primary` | `surface.primary` | 文字、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 8.88:1 | 1.4.3 | PASS |
| dark | `text.primary` | `surface.primary` | 大型標題 | 14.24:1 | 1.4.3 大字 | PASS |
| dark | `focus.indicator` | `surface.primary` | 外側焦點環 | 8.88:1 | 1.4.11 | PASS |
| dark | `border.subtle` | `surface.primary` | 裝飾分隔、dataTable.default 裝飾分隔 | 1.68:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `text.primary` | `surface.elevated` | 文字、card.default | 11.56:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `surface.elevated` | 文字、badge.default | 7.48:1 | 1.4.3 | PASS |
| dark | `accent.primary` | `surface.elevated` | 文字 | 7.21:1 | 1.4.3 | PASS |
| dark | `text.primary` | `surface.elevated` | 大型標題 | 11.56:1 | 1.4.3 大字 | PASS |
| dark | `focus.indicator` | `surface.elevated` | 外側焦點環 | 7.21:1 | 1.4.11 | PASS |
| dark | `border.subtle` | `surface.elevated` | 裝飾分隔、card.default 裝飾分隔 | 1.37:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `action.primary.text` | `action.primary.fill` | primaryButton.default、primaryButton.focusVisible | 9.95:1 | 1.4.3 | PASS |
| dark | `action.primary.fill` | `background.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 9.95:1 | 1.4.11 | PASS |
| dark | `action.primary.fill` | `surface.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 8.88:1 | 1.4.11 | PASS |
| dark | `action.primary.fill` | `surface.elevated` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 7.21:1 | 1.4.11 | PASS |
| dark | `action.primary.text` | `action.primary.hover` | primaryButton.hover | 12.28:1 | 1.4.3 | PASS |
| dark | `action.primary.hover` | `background.primary` | primaryButton.hover 按鈕輪廓 | 12.28:1 | 1.4.11 | PASS |
| dark | `action.primary.hover` | `surface.primary` | primaryButton.hover 按鈕輪廓 | 10.95:1 | 1.4.11 | PASS |
| dark | `action.primary.hover` | `surface.elevated` | primaryButton.hover 按鈕輪廓 | 8.89:1 | 1.4.11 | PASS |
| dark | `action.primary.text` | `action.primary.active` | primaryButton.active | 7.95:1 | 1.4.3 | PASS |
| dark | `action.primary.active` | `background.primary` | primaryButton.active 按鈕輪廓 | 7.95:1 | 1.4.11 | PASS |
| dark | `action.primary.active` | `surface.primary` | primaryButton.active 按鈕輪廓 | 7.09:1 | 1.4.11 | PASS |
| dark | `action.primary.active` | `surface.elevated` | primaryButton.active 按鈕輪廓 | 5.76:1 | 1.4.11 | PASS |
| dark | `state.disabled.text` | `state.disabled.fill` | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | 4.16:1 | 1.4.3 停用 | NOT_APPLICABLE |
| dark | `text.primary` | `action.secondary.fill` | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 14.24:1 | 1.4.3 | PASS |
| dark | `border.control` | `action.secondary.fill` | secondaryButton.default 內側邊界、secondaryButton.focusVisible 內側邊界、input.focusVisible 內側邊界、tab.default 內側邊界、tab.focusVisible 內側邊界 | 4.55:1 | 1.4.11 | PASS |
| dark | `border.control` | `background.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 5.11:1 | 1.4.11 | PASS |
| dark | `border.control` | `surface.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 內側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 4.55:1 | 1.4.11 | PASS |
| dark | `border.control` | `surface.elevated` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 3.70:1 | 1.4.11 | PASS |
| dark | `text.primary` | `action.secondary.hover` | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 11.08:1 | 1.4.3 | PASS |
| dark | `border.control` | `action.secondary.hover` | secondaryButton.hover 內側邊界、input.hover 內側邊界、tab.hover 內側邊界 | 3.54:1 | 1.4.11 | PASS |
| dark | `text.primary` | `action.secondary.active` | secondaryButton.active、input.active、tab.active | 9.42:1 | 1.4.3 | PASS |
| dark | `border.control` | `action.secondary.active` | secondaryButton.active 內側邊界、input.active 內側邊界、tab.active 內側邊界 | 3.02:1 | 1.4.11 | PASS |
| dark | `text.primary` | `state.selected.fill` | tab.selected、dataTable.selected | 9.42:1 | 1.4.3 | PASS |
| dark | `border.control` | `state.selected.fill` | tab.selected 內側邊界 | 3.02:1 | 1.4.11 | PASS |
| dark | `focus.indicator` | `state.selected.fill` | tab.selected 必要標記、dataTable.selected 必要標記 | 5.88:1 | 1.4.11 | PASS |
| dark | `semantic.positive` | `surface.elevated` | badge.positive | 8.09:1 | 1.4.3 | PASS |
| dark | `semantic.warning` | `surface.elevated` | badge.warning | 9.14:1 | 1.4.3 | PASS |
| dark | `semantic.negative` | `surface.elevated` | badge.negative | 6.63:1 | 1.4.3 | PASS |
| dark | `semantic.information` | `surface.elevated` | badge.information | 7.21:1 | 1.4.3 | PASS |
| dark | `tooltip.text` | `tooltip.surface` | tooltip.default | 11.56:1 | 1.4.3 | PASS |
| dark | `tooltip.border` | `tooltip.surface` | tooltip.default 內側邊界 | 3.70:1 | 1.4.11 | PASS |
| dark | `tooltip.border` | `background.primary` | tooltip.default 外側邊界 | 5.11:1 | 1.4.11 | PASS |
| dark | `tooltip.border` | `surface.primary` | tooltip.default 外側邊界 | 4.55:1 | 1.4.11 | PASS |
| dark | `tooltip.border` | `surface.elevated` | tooltip.default 外側邊界 | 3.70:1 | 1.4.11 | PASS |
| dark | `chart.text` | `chart.surface` | chartContainer.default | 9.22:1 | 1.4.3 | PASS |
| dark | `chart.reference` | `chart.surface` | chartContainer.default 必要標記 | 4.55:1 | 1.4.11 | PASS |
| dark | `chart.grid` | `chart.surface` | 背景格線 | 1.68:1 | 1.4.11 裝飾 | NOT_APPLICABLE |

| 主題 | 前景／指標 | 背景 | 比值 | 判定 |
|---|---|---|---|---|
| light、dark | 必要文字 | glow.ambient 的座標依賴合成 | 需最終背景 | UNVERIFIED |
| light、dark | 焦點／必要邊界 | 非核准外表面或浮層陰影的合成區 | 需最終相鄰背景 | UNVERIFIED |

## CP07 Input 移轉配對

| 主題 | 前景 token | 背景 token | 用途 | 對比 | 準則 | 判定 |
|---|---|---|---|---:|---|---|
| light | `text.secondary` | `action.secondary.hover` | Input hover 提示 | 6.14:1 | 1.4.3 | PASS |
| light | `text.secondary` | `action.secondary.active` | Input active 提示 | 5.78:1 | 1.4.3 | PASS |
| light | `text.secondary` | `action.secondary.fill` | Input focusVisible 提示 | 7.18:1 | 1.4.3 | PASS |
| light | `semantic.negative` | `surface.primary` | Input 錯誤文字、標記與內外邊界 | 7.82:1 | 1.4.3／1.4.11 | PASS |
| light | `semantic.negative` | `background.primary` | Input 錯誤外邊界 | 7.22:1 | 1.4.11 | PASS |
| dark | `text.secondary` | `action.secondary.hover` | Input hover 提示 | 7.17:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `action.secondary.active` | Input active 提示 | 6.10:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `action.secondary.fill` | Input focusVisible 提示 | 9.22:1 | 1.4.3 | PASS |
| dark | `semantic.negative` | `surface.primary` | Input 錯誤文字、標記與內外邊界 | 8.16:1 | 1.4.3／1.4.11 | PASS |
| dark | `semantic.negative` | `background.primary` | Input 錯誤外邊界 | 9.15:1 | 1.4.11 | PASS |
