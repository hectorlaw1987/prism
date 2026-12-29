# 核准 sRGB 配對
PROPOSED。依線性化 sRGB 相對亮度，以未四捨五入比值判定。一般文字 4.5:1，大字 3:1（本表實底正文門檻亦涵蓋大字），必要非文字標記 3:1。裝飾邊界與停用僅限其語義範圍。三種外環宿主與 3D.1 相同，必須有間隙。
| 主題 | 前景 color.* | 背景 color.* | 前景色 | 背景色 | 用途 | 門檻 | 比值 | 結果 |
|---|---|---|---|---|---|---|---|---|
| light | accent.primary | background.primary | #005577 | #E6F3FF | 連結及各態 | 4.5 | 7.26 | PASS |
| light | accent.primary | surface.elevated | #005577 | #DCEEFD | 連結及各態 | 4.5 | 6.90 | PASS |
| light | accent.primary | surface.primary | #005577 | #F8FFFF | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 8.08 | PASS |
| light | action.primary.active | background.primary | #003654 | #E6F3FF | primaryButton.active 填面外界 | 3 | 11.25 | PASS |
| light | action.primary.active | surface.elevated | #003654 | #DCEEFD | primaryButton.active 填面外界 | 3 | 10.69 | PASS |
| light | action.primary.active | surface.primary | #003654 | #F8FFFF | primaryButton.active 填面外界 | 3 | 12.53 | PASS |
| light | action.primary.fill | background.primary | #014969 | #E6F3FF | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.63 | PASS |
| light | action.primary.fill | surface.elevated | #014969 | #DCEEFD | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.20 | PASS |
| light | action.primary.fill | surface.primary | #014969 | #F8FFFF | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 9.61 | PASS |
| light | action.primary.hover | background.primary | #00405F | #E6F3FF | primaryButton.hover 填面外界 | 3 | 9.81 | PASS |
| light | action.primary.hover | surface.elevated | #00405F | #DCEEFD | primaryButton.hover 填面外界 | 3 | 9.32 | PASS |
| light | action.primary.hover | surface.primary | #00405F | #F8FFFF | primaryButton.hover 填面外界 | 3 | 10.92 | PASS |
| light | action.primary.text | action.primary.active | #F8FFFF | #003654 | primaryButton.active | 4.5 | 12.53 | PASS |
| light | action.primary.text | action.primary.fill | #F8FFFF | #014969 | primaryButton.default、primaryButton.focusVisible | 4.5 | 9.61 | PASS |
| light | action.primary.text | action.primary.hover | #F8FFFF | #00405F | primaryButton.hover | 4.5 | 10.92 | PASS |
| light | border.control | action.secondary.active | #517389 | #C2E0F1 | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.66 | PASS |
| light | border.control | action.secondary.fill | #517389 | #E2F3FF | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 4.44 | PASS |
| light | border.control | action.secondary.hover | #517389 | #D2E9F9 | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 4.03 | PASS |
| light | border.control | background.primary | #517389 | #E6F3FF | 控制邊界／必要外框 | 3 | 4.47 | PASS |
| light | border.control | state.selected.fill | #517389 | #C8E6F5 | tab.selected 邊界 | 3 | 3.87 | PASS |
| light | border.control | surface.elevated | #517389 | #DCEEFD | 控制邊界／必要外框 | 3 | 4.25 | PASS |
| light | border.control | surface.primary | #517389 | #F8FFFF | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 4.98 | PASS |
| light | border.subtle | background.primary | #B3CBDD | #E6F3FF | 裝飾分隔 | — | 1.49 | NOT_APPLICABLE |
| light | border.subtle | surface.elevated | #B3CBDD | #DCEEFD | 裝飾分隔、card.default 裝飾分隔 | — | 1.41 | NOT_APPLICABLE |
| light | border.subtle | surface.primary | #B3CBDD | #F8FFFF | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.66 | NOT_APPLICABLE |
| light | chart.grid | chart.surface | #B3CBDD | #F8FFFF | chartContainer.default 裝飾格線、裝飾格線 | — | 1.66 | NOT_APPLICABLE |
| light | chart.reference | chart.surface | #517389 | #F8FFFF | chartContainer.default 標記、有意義的基線 | 3 | 4.98 | PASS |
| light | chart.text | chart.surface | #0C263B | #F8FFFF | chartContainer.default | 4.5 | 15.29 | PASS |
| light | focus.indicator | background.primary | #005577 | #E6F3FF | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 7.26 | PASS |
| light | focus.indicator | state.selected.fill | #005577 | #C8E6F5 | tab.selected 標記、dataTable.selected 標記 | 3 | 6.27 | PASS |
| light | focus.indicator | surface.elevated | #005577 | #DCEEFD | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 6.90 | PASS |
| light | focus.indicator | surface.primary | #005577 | #F8FFFF | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 8.08 | PASS |
| light | semantic.information | surface.elevated | #194C8E | #DCEEFD | badge.information | 4.5 | 7.17 | PASS |
| light | semantic.negative | surface.elevated | #912F4C | #DCEEFD | badge.negative | 4.5 | 6.52 | PASS |
| light | semantic.negative | surface.primary | #912F4C | #F8FFFF | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 7.64 | PASS |
| light | semantic.negative | surface.primary | #912F4C | #F8FFFF | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 7.64 | PASS |
| light | semantic.positive | surface.elevated | #126254 | #DCEEFD | badge.positive | 4.5 | 6.10 | PASS |
| light | semantic.warning | surface.elevated | #6B5021 | #DCEEFD | badge.warning | 4.5 | 6.33 | PASS |
| light | state.disabled.text | state.disabled.fill | #597488 | #D9E8F6 | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 3.93 | NOT_APPLICABLE |
| light | text.primary | action.secondary.active | #0C263B | #C2E0F1 | secondaryButton.active、input.active、tab.active | 4.5 | 11.23 | PASS |
| light | text.primary | action.secondary.fill | #0C263B | #E2F3FF | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 13.64 | PASS |
| light | text.primary | action.secondary.hover | #0C263B | #D2E9F9 | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 12.36 | PASS |
| light | text.primary | background.primary | #0C263B | #E6F3FF | 正文與表標 | 4.5 | 13.74 | PASS |
| light | text.primary | state.selected.fill | #0C263B | #C8E6F5 | tab.selected、dataTable.selected | 4.5 | 11.87 | PASS |
| light | text.primary | surface.elevated | #0C263B | #DCEEFD | 正文與表標、card.default | 4.5 | 13.05 | PASS |
| light | text.primary | surface.primary | #0C263B | #F8FFFF | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 15.29 | PASS |
| light | text.secondary | action.secondary.active | #324F66 | #C2E0F1 | input.active 輔助文字 | 4.5 | 6.23 | PASS |
| light | text.secondary | action.secondary.fill | #324F66 | #E2F3FF | input.focusVisible 輔助文字 | 4.5 | 7.56 | PASS |
| light | text.secondary | action.secondary.hover | #324F66 | #D2E9F9 | input.hover 輔助文字 | 4.5 | 6.85 | PASS |
| light | text.secondary | background.primary | #324F66 | #E6F3FF | 圖說、腳註、來源 | 4.5 | 7.62 | PASS |
| light | text.secondary | surface.elevated | #324F66 | #DCEEFD | 圖說、腳註、來源、badge.default | 4.5 | 7.23 | PASS |
| light | text.secondary | surface.primary | #324F66 | #F8FFFF | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 8.48 | PASS |
| light | tooltip.border | surface.primary | #517389 | #F8FFFF | tooltip.default 邊界 | 3 | 4.98 | PASS |
| light | tooltip.border | tooltip.surface | #517389 | #DCEEFD | tooltip.default 邊界 | 3 | 4.25 | PASS |
| light | tooltip.text | tooltip.surface | #0C263B | #DCEEFD | tooltip.default | 4.5 | 13.05 | PASS |
| light | semantic.negative | background.primary | #912F4C | #E6F3FF | input.error、input.errorFocusVisible 外側邊界 | 3 | 6.86 | PASS |
| light | semantic.negative | surface.elevated | #912F4C | #DCEEFD | input.error、input.errorFocusVisible 外側邊界 | 3 | 6.52 | PASS |
| light | tooltip.border | background.primary | #517389 | #E6F3FF | tooltip.default 外側邊界 | 3 | 4.47 | PASS |
| light | tooltip.border | surface.elevated | #517389 | #DCEEFD | tooltip.default 外側邊界 | 3 | 4.25 | PASS |
| dark | accent.primary | background.primary | #8DDDEF | #091E32 | 連結及各態 | 4.5 | 11.04 | PASS |
| dark | accent.primary | surface.elevated | #8DDDEF | #19364E | 連結及各態 | 4.5 | 8.17 | PASS |
| dark | accent.primary | surface.primary | #8DDDEF | #112A40 | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 9.60 | PASS |
| dark | action.primary.active | background.primary | #C0F3FF | #091E32 | primaryButton.active 填面外界 | 3 | 14.08 | PASS |
| dark | action.primary.active | surface.elevated | #C0F3FF | #19364E | primaryButton.active 填面外界 | 3 | 10.43 | PASS |
| dark | action.primary.active | surface.primary | #C0F3FF | #112A40 | primaryButton.active 填面外界 | 3 | 12.25 | PASS |
| dark | action.primary.fill | background.primary | #9AE4F5 | #091E32 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 11.89 | PASS |
| dark | action.primary.fill | surface.elevated | #9AE4F5 | #19364E | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.81 | PASS |
| dark | action.primary.fill | surface.primary | #9AE4F5 | #112A40 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 10.35 | PASS |
| dark | action.primary.hover | background.primary | #ACEDFD | #091E32 | primaryButton.hover 填面外界 | 3 | 13.10 | PASS |
| dark | action.primary.hover | surface.elevated | #ACEDFD | #19364E | primaryButton.hover 填面外界 | 3 | 9.70 | PASS |
| dark | action.primary.hover | surface.primary | #ACEDFD | #112A40 | primaryButton.hover 填面外界 | 3 | 11.40 | PASS |
| dark | action.primary.text | action.primary.active | #09293D | #C0F3FF | primaryButton.active | 4.5 | 12.54 | PASS |
| dark | action.primary.text | action.primary.fill | #09293D | #9AE4F5 | primaryButton.default、primaryButton.focusVisible | 4.5 | 10.59 | PASS |
| dark | action.primary.text | action.primary.hover | #09293D | #ACEDFD | primaryButton.hover | 4.5 | 11.66 | PASS |
| dark | border.control | action.secondary.active | #95ABBD | #2B546D | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.41 | PASS |
| dark | border.control | action.secondary.fill | #95ABBD | #193850 | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 5.13 | PASS |
| dark | border.control | action.secondary.hover | #95ABBD | #214660 | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 4.19 | PASS |
| dark | border.control | background.primary | #95ABBD | #091E32 | 控制邊界／必要外框 | 3 | 7.11 | PASS |
| dark | border.control | state.selected.fill | #95ABBD | #224860 | tab.selected 邊界 | 3 | 4.08 | PASS |
| dark | border.control | surface.elevated | #95ABBD | #19364E | 控制邊界／必要外框 | 3 | 5.26 | PASS |
| dark | border.control | surface.primary | #95ABBD | #112A40 | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 6.18 | PASS |
| dark | border.subtle | background.primary | #345369 | #091E32 | 裝飾分隔 | — | 2.08 | NOT_APPLICABLE |
| dark | border.subtle | surface.elevated | #345369 | #19364E | 裝飾分隔、card.default 裝飾分隔 | — | 1.54 | NOT_APPLICABLE |
| dark | border.subtle | surface.primary | #345369 | #112A40 | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.81 | NOT_APPLICABLE |
| dark | chart.grid | chart.surface | #345369 | #112A40 | chartContainer.default 裝飾格線、裝飾格線 | — | 1.81 | NOT_APPLICABLE |
| dark | chart.reference | chart.surface | #95ABBD | #112A40 | chartContainer.default 標記、有意義的基線 | 3 | 6.18 | PASS |
| dark | chart.text | chart.surface | #E3F7FF | #112A40 | chartContainer.default | 4.5 | 13.31 | PASS |
| dark | focus.indicator | background.primary | #8DDDEF | #091E32 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 11.04 | PASS |
| dark | focus.indicator | state.selected.fill | #8DDDEF | #224860 | tab.selected 標記、dataTable.selected 標記 | 3 | 6.34 | PASS |
| dark | focus.indicator | surface.elevated | #8DDDEF | #19364E | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 8.17 | PASS |
| dark | focus.indicator | surface.primary | #8DDDEF | #112A40 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 9.60 | PASS |
| dark | semantic.information | surface.elevated | #AFD5FF | #19364E | badge.information | 4.5 | 8.21 | PASS |
| dark | semantic.negative | surface.elevated | #F8BAD1 | #19364E | badge.negative | 4.5 | 7.70 | PASS |
| dark | semantic.negative | surface.primary | #F8BAD1 | #112A40 | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 9.05 | PASS |
| dark | semantic.negative | surface.primary | #F8BAD1 | #112A40 | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 9.05 | PASS |
| dark | semantic.positive | surface.elevated | #9DE1D2 | #19364E | badge.positive | 4.5 | 8.42 | PASS |
| dark | semantic.warning | surface.elevated | #F0D8A3 | #19364E | badge.warning | 4.5 | 8.97 | PASS |
| dark | state.disabled.text | state.disabled.fill | #A3BFD0 | #223B50 | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 6.04 | NOT_APPLICABLE |
| dark | text.primary | action.secondary.active | #E3F7FF | #2B546D | secondaryButton.active、input.active、tab.active | 4.5 | 7.34 | PASS |
| dark | text.primary | action.secondary.fill | #E3F7FF | #193850 | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 11.04 | PASS |
| dark | text.primary | action.secondary.hover | #E3F7FF | #214660 | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 9.01 | PASS |
| dark | text.primary | background.primary | #E3F7FF | #091E32 | 正文與表標 | 4.5 | 15.29 | PASS |
| dark | text.primary | state.selected.fill | #E3F7FF | #224860 | tab.selected、dataTable.selected | 4.5 | 8.79 | PASS |
| dark | text.primary | surface.elevated | #E3F7FF | #19364E | 正文與表標、card.default | 4.5 | 11.32 | PASS |
| dark | text.primary | surface.primary | #E3F7FF | #112A40 | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 13.31 | PASS |
| dark | text.secondary | action.secondary.active | #B2CEDF | #2B546D | input.active 輔助文字 | 4.5 | 4.93 | PASS |
| dark | text.secondary | action.secondary.fill | #B2CEDF | #193850 | input.focusVisible 輔助文字 | 4.5 | 7.42 | PASS |
| dark | text.secondary | action.secondary.hover | #B2CEDF | #214660 | input.hover 輔助文字 | 4.5 | 6.06 | PASS |
| dark | text.secondary | background.primary | #B2CEDF | #091E32 | 圖說、腳註、來源 | 4.5 | 10.28 | PASS |
| dark | text.secondary | surface.elevated | #B2CEDF | #19364E | 圖說、腳註、來源、badge.default | 4.5 | 7.62 | PASS |
| dark | text.secondary | surface.primary | #B2CEDF | #112A40 | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 8.95 | PASS |
| dark | tooltip.border | surface.primary | #95ABBD | #112A40 | tooltip.default 邊界 | 3 | 6.18 | PASS |
| dark | tooltip.border | tooltip.surface | #95ABBD | #19364E | tooltip.default 邊界 | 3 | 5.26 | PASS |
| dark | tooltip.text | tooltip.surface | #E3F7FF | #19364E | tooltip.default | 4.5 | 11.32 | PASS |
| dark | semantic.negative | background.primary | #F8BAD1 | #091E32 | input.error、input.errorFocusVisible 外側邊界 | 3 | 10.40 | PASS |
| dark | semantic.negative | surface.elevated | #F8BAD1 | #19364E | input.error、input.errorFocusVisible 外側邊界 | 3 | 7.70 | PASS |
| dark | tooltip.border | background.primary | #95ABBD | #091E32 | tooltip.default 外側邊界 | 3 | 7.11 | PASS |
| dark | tooltip.border | surface.elevated | #95ABBD | #19364E | tooltip.default 外側邊界 | 3 | 5.26 | PASS |
| light | chart.series.primary | chart.surface | #254FA2 | #F8FFFF | 直標主序列 | 3 | 7.63 | PASS |
| light | chart.series.secondary | chart.surface | #963A64 | #F8FFFF | 短虛線及形狀副序列 | 3 | 6.72 | PASS |
| light | chart.highlight | chart.surface | #794820 | #F8FFFF | 選中描邊 | 3 | 7.51 | PASS |
| light | chart.highlight | chart.surface | #794820 | #F8FFFF | 選中文字 | 4.5 | 7.51 | PASS |
| light | chart.uncertaintyEdge | chart.surface | #52667A | #F8FFFF | 區間實線界標 | 3 | 5.86 | PASS |
| dark | chart.series.primary | chart.surface | #A3BAFF | #112A40 | 直標主序列 | 3 | 7.71 | PASS |
| dark | chart.series.secondary | chart.surface | #FFABD0 | #112A40 | 短虛線及形狀副序列 | 3 | 8.39 | PASS |
| dark | chart.highlight | chart.surface | #FFD3A6 | #112A40 | 選中描邊 | 3 | 10.58 | PASS |
| dark | chart.highlight | chart.surface | #FFD3A6 | #112A40 | 選中文字 | 4.5 | 10.58 | PASS |
| dark | chart.uncertaintyEdge | chart.surface | #A0B8D0 | #112A40 | 區間實線界標 | 3 | 7.18 | PASS |

區間有清楚邊界、文字及折線區別。透明填色、標記互疊、相鄰系列及任意使用者配色未驗，不能以色差代替形狀、線型或明文標示。

系列色及區間邊界只核准表列圖面實底。直標文字使用 chart.text；高亮文字另以 4.5:1 驗證。系列、資料狀態與缺值由各自的可辨線索表達。配色對底色通過不足以證明系列能互辨。
