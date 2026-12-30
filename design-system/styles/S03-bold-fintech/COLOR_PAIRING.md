# 核准配色與驗證

**PROPOSED**。表列 sRGB 不透明配對。通道先除以 255，值 ≤0.04045 再除以 12.92，其餘取 ((x+0.055)/1.055)^2.4。加權 0.2126、0.7152、0.0722 後用 (L亮+0.05)/(L暗+0.05)。判定使用未四捨五入結果。一般文字 4.5:1，大字與有資訊的非文字標記 3:1。裝飾格線、分隔及停用項不適用門檻，唯讀資訊仍依文字標準。外側焦點環由核准表面隔開，未知背景須另測。

影像上的文字及半透明漸層合成為 **UNVERIFIED**；必要資訊移入核准的實底。此表核對 token 配對，實際 WCAG 2.2 AA 符合性須另行驗證。

| 主題 | 前景 color.* | 背景 color.* | 用途 | 比值 | 準則 | 結果 |
|---|---|---|---|---:|---|---|
| light | `text.primary` | `background.primary` | 文字 | 14.49:1 | 1.4.3 | PASS |
| light | `text.secondary` | `background.primary` | 文字 | 7.41:1 | 1.4.3 | PASS |
| light | `accent.primary` | `background.primary` | 文字 | 9.25:1 | 1.4.3 | PASS |
| light | `text.primary` | `background.primary` | 大型標題 | 14.49:1 | 1.4.3 大字 | PASS |
| light | `focus.indicator` | `background.primary` | 外側焦點環 | 9.25:1 | 1.4.11 | PASS |
| light | `border.subtle` | `background.primary` | 裝飾分隔 | 1.32:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| light | `text.primary` | `surface.primary` | 文字、input.default、dataTable.default、dataTable.focusVisible | 15.82:1 | 1.4.3 | PASS |
| light | `text.secondary` | `surface.primary` | 文字、input.default 輔助文字 | 8.10:1 | 1.4.3 | PASS |
| light | `accent.primary` | `surface.primary` | 文字、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 10.10:1 | 1.4.3 | PASS |
| light | `text.primary` | `surface.primary` | 大型標題 | 15.82:1 | 1.4.3 大字 | PASS |
| light | `focus.indicator` | `surface.primary` | 外側焦點環 | 10.10:1 | 1.4.11 | PASS |
| light | `border.subtle` | `surface.primary` | 裝飾分隔、dataTable.default 裝飾分隔 | 1.44:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| light | `text.primary` | `surface.elevated` | 文字、card.default | 15.82:1 | 1.4.3 | PASS |
| light | `text.secondary` | `surface.elevated` | 文字、badge.default | 8.10:1 | 1.4.3 | PASS |
| light | `accent.primary` | `surface.elevated` | 文字 | 10.10:1 | 1.4.3 | PASS |
| light | `text.primary` | `surface.elevated` | 大型標題 | 15.82:1 | 1.4.3 大字 | PASS |
| light | `focus.indicator` | `surface.elevated` | 外側焦點環 | 10.10:1 | 1.4.11 | PASS |
| light | `border.subtle` | `surface.elevated` | 裝飾分隔、card.default 裝飾分隔 | 1.44:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| light | `action.primary.text` | `action.primary.fill` | primaryButton.default、primaryButton.focusVisible | 10.10:1 | 1.4.3 | PASS |
| light | `action.primary.fill` | `background.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 9.25:1 | 1.4.11 | PASS |
| light | `action.primary.fill` | `surface.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 10.10:1 | 1.4.11 | PASS |
| light | `action.primary.fill` | `surface.elevated` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 10.10:1 | 1.4.11 | PASS |
| light | `action.primary.text` | `action.primary.hover` | primaryButton.hover | 11.86:1 | 1.4.3 | PASS |
| light | `action.primary.hover` | `background.primary` | primaryButton.hover 按鈕輪廓 | 10.86:1 | 1.4.11 | PASS |
| light | `action.primary.hover` | `surface.primary` | primaryButton.hover 按鈕輪廓 | 11.86:1 | 1.4.11 | PASS |
| light | `action.primary.hover` | `surface.elevated` | primaryButton.hover 按鈕輪廓 | 11.86:1 | 1.4.11 | PASS |
| light | `action.primary.text` | `action.primary.active` | primaryButton.active | 13.63:1 | 1.4.3 | PASS |
| light | `action.primary.active` | `background.primary` | primaryButton.active 按鈕輪廓 | 12.48:1 | 1.4.11 | PASS |
| light | `action.primary.active` | `surface.primary` | primaryButton.active 按鈕輪廓 | 13.63:1 | 1.4.11 | PASS |
| light | `action.primary.active` | `surface.elevated` | primaryButton.active 按鈕輪廓 | 13.63:1 | 1.4.11 | PASS |
| light | `state.disabled.text` | `state.disabled.fill` | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | 4.78:1 | 1.4.3 停用 | NOT_APPLICABLE |
| light | `text.primary` | `action.secondary.fill` | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 15.82:1 | 1.4.3 | PASS |
| light | `border.control` | `action.secondary.fill` | secondaryButton.default 內側邊界、secondaryButton.focusVisible 內側邊界、input.focusVisible 內側邊界、tab.default 內側邊界、tab.focusVisible 內側邊界 | 5.16:1 | 1.4.11 | PASS |
| light | `border.control` | `background.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 4.73:1 | 1.4.11 | PASS |
| light | `border.control` | `surface.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 內側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 5.16:1 | 1.4.11 | PASS |
| light | `border.control` | `surface.elevated` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 5.16:1 | 1.4.11 | PASS |
| light | `text.primary` | `action.secondary.hover` | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 13.62:1 | 1.4.3 | PASS |
| light | `border.control` | `action.secondary.hover` | secondaryButton.hover 內側邊界、input.hover 內側邊界、tab.hover 內側邊界 | 4.44:1 | 1.4.11 | PASS |
| light | `text.primary` | `action.secondary.active` | secondaryButton.active、input.active、tab.active | 12.31:1 | 1.4.3 | PASS |
| light | `border.control` | `action.secondary.active` | secondaryButton.active 內側邊界、input.active 內側邊界、tab.active 內側邊界 | 4.01:1 | 1.4.11 | PASS |
| light | `text.primary` | `state.selected.fill` | tab.selected、dataTable.selected | 12.31:1 | 1.4.3 | PASS |
| light | `border.control` | `state.selected.fill` | tab.selected 內側邊界 | 4.01:1 | 1.4.11 | PASS |
| light | `focus.indicator` | `state.selected.fill` | tab.selected 必要標記、dataTable.selected 必要標記 | 7.85:1 | 1.4.11 | PASS |
| light | `semantic.positive` | `surface.elevated` | badge.positive | 8.16:1 | 1.4.3 | PASS |
| light | `semantic.warning` | `surface.elevated` | badge.warning | 7.48:1 | 1.4.3 | PASS |
| light | `semantic.negative` | `surface.elevated` | badge.negative | 7.70:1 | 1.4.3 | PASS |
| light | `semantic.information` | `surface.elevated` | badge.information | 10.10:1 | 1.4.3 | PASS |
| light | `tooltip.text` | `tooltip.surface` | tooltip.default | 15.82:1 | 1.4.3 | PASS |
| light | `tooltip.border` | `tooltip.surface` | tooltip.default 內側邊界 | 5.16:1 | 1.4.11 | PASS |
| light | `tooltip.border` | `background.primary` | tooltip.default 外側邊界 | 4.73:1 | 1.4.11 | PASS |
| light | `tooltip.border` | `surface.primary` | tooltip.default 外側邊界 | 5.16:1 | 1.4.11 | PASS |
| light | `tooltip.border` | `surface.elevated` | tooltip.default 外側邊界 | 5.16:1 | 1.4.11 | PASS |
| light | `chart.text` | `chart.surface` | chartContainer.default | 8.10:1 | 1.4.3 | PASS |
| light | `chart.reference` | `chart.surface` | chartContainer.default 必要標記 | 5.16:1 | 1.4.11 | PASS |
| light | `chart.grid` | `chart.surface` | 背景格線 | 1.44:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `text.primary` | `background.primary` | 文字 | 16.93:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `background.primary` | 文字 | 11.34:1 | 1.4.3 | PASS |
| dark | `accent.primary` | `background.primary` | 文字 | 10.52:1 | 1.4.3 | PASS |
| dark | `text.primary` | `background.primary` | 大型標題 | 16.93:1 | 1.4.3 大字 | PASS |
| dark | `focus.indicator` | `background.primary` | 外側焦點環 | 10.52:1 | 1.4.11 | PASS |
| dark | `border.subtle` | `background.primary` | 裝飾分隔 | 1.86:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `text.primary` | `surface.primary` | 文字、input.default、dataTable.default、dataTable.focusVisible | 15.51:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `surface.primary` | 文字、input.default 輔助文字 | 10.38:1 | 1.4.3 | PASS |
| dark | `accent.primary` | `surface.primary` | 文字、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 9.63:1 | 1.4.3 | PASS |
| dark | `text.primary` | `surface.primary` | 大型標題 | 15.51:1 | 1.4.3 大字 | PASS |
| dark | `focus.indicator` | `surface.primary` | 外側焦點環 | 9.63:1 | 1.4.11 | PASS |
| dark | `border.subtle` | `surface.primary` | 裝飾分隔、dataTable.default 裝飾分隔 | 1.70:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `text.primary` | `surface.elevated` | 文字、card.default | 13.55:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `surface.elevated` | 文字、badge.default | 9.07:1 | 1.4.3 | PASS |
| dark | `accent.primary` | `surface.elevated` | 文字 | 8.42:1 | 1.4.3 | PASS |
| dark | `text.primary` | `surface.elevated` | 大型標題 | 13.55:1 | 1.4.3 大字 | PASS |
| dark | `focus.indicator` | `surface.elevated` | 外側焦點環 | 8.42:1 | 1.4.11 | PASS |
| dark | `border.subtle` | `surface.elevated` | 裝飾分隔、card.default 裝飾分隔 | 1.49:1 | 1.4.11 裝飾 | NOT_APPLICABLE |
| dark | `action.primary.text` | `action.primary.fill` | primaryButton.default、primaryButton.focusVisible | 10.52:1 | 1.4.3 | PASS |
| dark | `action.primary.fill` | `background.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 10.52:1 | 1.4.11 | PASS |
| dark | `action.primary.fill` | `surface.primary` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 9.63:1 | 1.4.11 | PASS |
| dark | `action.primary.fill` | `surface.elevated` | primaryButton.default 按鈕輪廓、primaryButton.focusVisible 按鈕輪廓 | 8.42:1 | 1.4.11 | PASS |
| dark | `action.primary.text` | `action.primary.hover` | primaryButton.hover | 12.85:1 | 1.4.3 | PASS |
| dark | `action.primary.hover` | `background.primary` | primaryButton.hover 按鈕輪廓 | 12.85:1 | 1.4.11 | PASS |
| dark | `action.primary.hover` | `surface.primary` | primaryButton.hover 按鈕輪廓 | 11.77:1 | 1.4.11 | PASS |
| dark | `action.primary.hover` | `surface.elevated` | primaryButton.hover 按鈕輪廓 | 10.28:1 | 1.4.11 | PASS |
| dark | `action.primary.text` | `action.primary.active` | primaryButton.active | 8.46:1 | 1.4.3 | PASS |
| dark | `action.primary.active` | `background.primary` | primaryButton.active 按鈕輪廓 | 8.46:1 | 1.4.11 | PASS |
| dark | `action.primary.active` | `surface.primary` | primaryButton.active 按鈕輪廓 | 7.74:1 | 1.4.11 | PASS |
| dark | `action.primary.active` | `surface.elevated` | primaryButton.active 按鈕輪廓 | 6.77:1 | 1.4.11 | PASS |
| dark | `state.disabled.text` | `state.disabled.fill` | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | 4.92:1 | 1.4.3 停用 | NOT_APPLICABLE |
| dark | `text.primary` | `action.secondary.fill` | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 15.51:1 | 1.4.3 | PASS |
| dark | `border.control` | `action.secondary.fill` | secondaryButton.default 內側邊界、secondaryButton.focusVisible 內側邊界、input.focusVisible 內側邊界、tab.default 內側邊界、tab.focusVisible 內側邊界 | 5.68:1 | 1.4.11 | PASS |
| dark | `border.control` | `background.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 6.20:1 | 1.4.11 | PASS |
| dark | `border.control` | `surface.primary` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 內側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 5.68:1 | 1.4.11 | PASS |
| dark | `border.control` | `surface.elevated` | secondaryButton.default 外側邊界、secondaryButton.hover 外側邊界、secondaryButton.active 外側邊界、secondaryButton.focusVisible 外側邊界、input.default 外側邊界、input.hover 外側邊界、input.active 外側邊界、input.focusVisible 外側邊界、tab.default 外側邊界、tab.hover 外側邊界、tab.active 外側邊界、tab.focusVisible 外側邊界、tab.selected 外側邊界 | 4.96:1 | 1.4.11 | PASS |
| dark | `text.primary` | `action.secondary.hover` | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 11.92:1 | 1.4.3 | PASS |
| dark | `border.control` | `action.secondary.hover` | secondaryButton.hover 內側邊界、input.hover 內側邊界、tab.hover 內側邊界 | 4.37:1 | 1.4.11 | PASS |
| dark | `text.primary` | `action.secondary.active` | secondaryButton.active、input.active、tab.active | 10.18:1 | 1.4.3 | PASS |
| dark | `border.control` | `action.secondary.active` | secondaryButton.active 內側邊界、input.active 內側邊界、tab.active 內側邊界 | 3.73:1 | 1.4.11 | PASS |
| dark | `text.primary` | `state.selected.fill` | tab.selected、dataTable.selected | 10.18:1 | 1.4.3 | PASS |
| dark | `border.control` | `state.selected.fill` | tab.selected 內側邊界 | 3.73:1 | 1.4.11 | PASS |
| dark | `focus.indicator` | `state.selected.fill` | tab.selected 必要標記、dataTable.selected 必要標記 | 6.32:1 | 1.4.11 | PASS |
| dark | `semantic.positive` | `surface.elevated` | badge.positive | 11.50:1 | 1.4.3 | PASS |
| dark | `semantic.warning` | `surface.elevated` | badge.warning | 10.68:1 | 1.4.3 | PASS |
| dark | `semantic.negative` | `surface.elevated` | badge.negative | 8.14:1 | 1.4.3 | PASS |
| dark | `semantic.information` | `surface.elevated` | badge.information | 8.42:1 | 1.4.3 | PASS |
| dark | `tooltip.text` | `tooltip.surface` | tooltip.default | 13.55:1 | 1.4.3 | PASS |
| dark | `tooltip.border` | `tooltip.surface` | tooltip.default 內側邊界 | 4.96:1 | 1.4.11 | PASS |
| dark | `tooltip.border` | `background.primary` | tooltip.default 外側邊界 | 6.20:1 | 1.4.11 | PASS |
| dark | `tooltip.border` | `surface.primary` | tooltip.default 外側邊界 | 5.68:1 | 1.4.11 | PASS |
| dark | `tooltip.border` | `surface.elevated` | tooltip.default 外側邊界 | 4.96:1 | 1.4.11 | PASS |
| dark | `chart.text` | `chart.surface` | chartContainer.default | 10.38:1 | 1.4.3 | PASS |
| dark | `chart.reference` | `chart.surface` | chartContainer.default 必要標記 | 5.68:1 | 1.4.11 | PASS |
| dark | `chart.grid` | `chart.surface` | 背景格線 | 1.70:1 | 1.4.11 裝飾 | NOT_APPLICABLE |

### 新增用途沿用的配對

`input.error` 和 `input.errorFocusVisible` 的欄位文字沿用 `text.primary / surface.primary`。錯誤圖示與訊息用不透明 `surface.primary`；輸入外框可位於 `background.primary`、`surface.primary` 或 `surface.elevated`。聚焦時保留錯誤邊框，外側焦點環以間隙隔開，焦點環兩側皆為同一核准宿主色，沿用表內相應 `focus.indicator` 配對。不得把焦點環直接貼在錯誤框上。文字連結狀態沿用原前後景配對，以底線區分。

| 主題 | 前景 color.* | 背景 color.* | 用途 | 比值 | 準則 | 結果 |
|---|---|---|---|---:|---|---|
| light | `semantic.negative` | `surface.primary` | 輸入錯誤文字 | 7.70:1 | 1.4.3 | PASS |
| light | `semantic.negative` | `surface.primary` | 輸入框錯誤邊界相鄰於欄位內部或同色宿主；錯誤圖示相鄰於訊息底 | 7.70:1 | 1.4.11 | PASS |
| light | `semantic.negative` | `surface.elevated` | 輸入框錯誤邊界相鄰於外側宿主 | 7.70:1 | 1.4.11 | PASS |
| light | `semantic.negative` | `background.primary` | 輸入框錯誤邊界相鄰於外側宿主 | 7.06:1 | 1.4.11 | PASS |
| dark | `semantic.negative` | `surface.primary` | 輸入錯誤文字 | 9.32:1 | 1.4.3 | PASS |
| dark | `semantic.negative` | `surface.primary` | 輸入框錯誤邊界相鄰於欄位內部或同色宿主；錯誤圖示相鄰於訊息底 | 9.32:1 | 1.4.11 | PASS |
| dark | `semantic.negative` | `surface.elevated` | 輸入框錯誤邊界相鄰於外側宿主 | 8.14:1 | 1.4.11 | PASS |
| dark | `semantic.negative` | `background.primary` | 輸入框錯誤邊界相鄰於外側宿主 | 10.18:1 | 1.4.11 | PASS |

## CP07 Input 移轉配對

| 主題 | 前景 token | 背景 token | 用途 | 對比 | 準則 | 判定 |
|---|---|---|---|---:|---|---|
| light | `text.secondary` | `action.secondary.hover` | Input hover 提示 | 6.97:1 | 1.4.3 | PASS |
| light | `text.secondary` | `action.secondary.active` | Input active 提示 | 6.30:1 | 1.4.3 | PASS |
| light | `text.secondary` | `action.secondary.fill` | Input focusVisible 提示 | 8.10:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `action.secondary.hover` | Input hover 提示 | 7.98:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `action.secondary.active` | Input active 提示 | 6.81:1 | 1.4.3 | PASS |
| dark | `text.secondary` | `action.secondary.fill` | Input focusVisible 提示 | 10.38:1 | 1.4.3 | PASS |
