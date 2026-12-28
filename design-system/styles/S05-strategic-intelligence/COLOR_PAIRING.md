# 核准配色與數學驗證

**PROPOSED**。以下為 PRISM 研究規格。

只核准表中不透明 sRGB 配對及明列宿主。一般文字、圖表標籤、註腳皆用 4.5:1；大型文字沿用此較嚴格配對，目標至少 3:1；有資訊邊界、標記與焦點用 3:1。外側環以間隙與控制或錯誤邊框分開，環兩側使用同一已核准宿主。裝飾結構、語意停用為不適用。透明、圖片疊字、漸層、中間動畫色及無明確背景的合成為 UNVERIFIED，必要資訊移入實底。使用線性化 sRGB 的 0.2126/0.7152/0.0722 加權亮度，以 (L 亮 + 0.05)/(L 暗 + 0.05) 未四捨五入值判定。完整 WCAG 仍須實作稽核。

| 主題 | 前景 | 背景 | 前景色 | 背景色 | 適用 | 門檻 | 比值 | 結果 |
|---|---|---|---|---|---|---|---|---|
| light | accent.primary | background.primary | #07556A | #EDF3F5 | 連結及各態 | 4.5 | 7.45 | PASS |
| light | accent.primary | surface.elevated | #07556A | #E3EEF0 | 連結及各態 | 4.5 | 7.05 | PASS |
| light | accent.primary | surface.primary | #07556A | #FFFFFF | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 8.34 | PASS |
| light | action.primary.active | background.primary | #043647 | #EDF3F5 | primaryButton.active 填面外界 | 3 | 11.54 | PASS |
| light | action.primary.active | surface.elevated | #043647 | #E3EEF0 | primaryButton.active 填面外界 | 3 | 10.93 | PASS |
| light | action.primary.active | surface.primary | #043647 | #FFFFFF | primaryButton.active 填面外界 | 3 | 12.93 | PASS |
| light | action.primary.fill | background.primary | #08495C | #EDF3F5 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.85 | PASS |
| light | action.primary.fill | surface.elevated | #08495C | #E3EEF0 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.38 | PASS |
| light | action.primary.fill | surface.primary | #08495C | #FFFFFF | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 9.92 | PASS |
| light | action.primary.hover | background.primary | #064052 | #EDF3F5 | primaryButton.hover 填面外界 | 3 | 10.06 | PASS |
| light | action.primary.hover | surface.elevated | #064052 | #E3EEF0 | primaryButton.hover 填面外界 | 3 | 9.53 | PASS |
| light | action.primary.hover | surface.primary | #064052 | #FFFFFF | primaryButton.hover 填面外界 | 3 | 11.27 | PASS |
| light | action.primary.text | action.primary.active | #FFFFFF | #043647 | primaryButton.active | 4.5 | 12.93 | PASS |
| light | action.primary.text | action.primary.fill | #FFFFFF | #08495C | primaryButton.default、primaryButton.focusVisible | 4.5 | 9.92 | PASS |
| light | action.primary.text | action.primary.hover | #FFFFFF | #064052 | primaryButton.hover | 4.5 | 11.27 | PASS |
| light | border.control | action.secondary.active | #58737C | #C9E0E4 | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.67 | PASS |
| light | border.control | action.secondary.fill | #58737C | #E9F3F5 | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 4.47 | PASS |
| light | border.control | action.secondary.hover | #58737C | #D9E9EC | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 4.04 | PASS |
| light | border.control | background.primary | #58737C | #EDF3F5 | 控制邊界／必要外框 | 3 | 4.51 | PASS |
| light | border.control | state.selected.fill | #58737C | #CFE6E8 | tab.selected 邊界 | 3 | 3.88 | PASS |
| light | border.control | surface.elevated | #58737C | #E3EEF0 | 控制邊界／必要外框 | 3 | 4.27 | PASS |
| light | border.control | surface.primary | #58737C | #FFFFFF | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 5.05 | PASS |
| light | border.subtle | background.primary | #BACBD0 | #EDF3F5 | 裝飾分隔 | — | 1.49 | NOT_APPLICABLE |
| light | border.subtle | surface.elevated | #BACBD0 | #E3EEF0 | 裝飾分隔、card.default 裝飾分隔 | — | 1.42 | NOT_APPLICABLE |
| light | border.subtle | surface.primary | #BACBD0 | #FFFFFF | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.67 | NOT_APPLICABLE |
| light | chart.grid | chart.surface | #BACBD0 | #FFFFFF | chartContainer.default 裝飾格線、裝飾格線 | — | 1.67 | NOT_APPLICABLE |
| light | chart.reference | chart.surface | #58737C | #FFFFFF | chartContainer.default 標記、有意義的基線 | 3 | 5.05 | PASS |
| light | chart.text | chart.surface | #13262E | #FFFFFF | chartContainer.default | 4.5 | 15.62 | PASS |
| light | focus.indicator | background.primary | #07556A | #EDF3F5 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 7.45 | PASS |
| light | focus.indicator | state.selected.fill | #07556A | #CFE6E8 | tab.selected 標記、dataTable.selected 標記 | 3 | 6.41 | PASS |
| light | focus.indicator | surface.elevated | #07556A | #E3EEF0 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 7.05 | PASS |
| light | focus.indicator | surface.primary | #07556A | #FFFFFF | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 8.34 | PASS |
| light | semantic.information | surface.elevated | #204C81 | #E3EEF0 | badge.information | 4.5 | 7.36 | PASS |
| light | semantic.negative | surface.elevated | #982F3F | #E3EEF0 | badge.negative | 4.5 | 6.31 | PASS |
| light | semantic.negative | surface.primary | #982F3F | #FFFFFF | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 7.46 | PASS |
| light | semantic.negative | surface.primary | #982F3F | #FFFFFF | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 7.46 | PASS |
| light | semantic.positive | surface.elevated | #196247 | #E3EEF0 | badge.positive | 4.5 | 6.17 | PASS |
| light | semantic.warning | surface.elevated | #725014 | #E3EEF0 | badge.warning | 4.5 | 6.18 | PASS |
| light | state.disabled.text | state.disabled.fill | #60747B | #E0E8E9 | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 3.94 | NOT_APPLICABLE |
| light | text.primary | action.secondary.active | #13262E | #C9E0E4 | secondaryButton.active、input.active、tab.active | 4.5 | 11.36 | PASS |
| light | text.primary | action.secondary.fill | #13262E | #E9F3F5 | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 13.84 | PASS |
| light | text.primary | action.secondary.hover | #13262E | #D9E9EC | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 12.51 | PASS |
| light | text.primary | background.primary | #13262E | #EDF3F5 | 正文與表標 | 4.5 | 13.94 | PASS |
| light | text.primary | state.selected.fill | #13262E | #CFE6E8 | tab.selected、dataTable.selected | 4.5 | 12.00 | PASS |
| light | text.primary | surface.elevated | #13262E | #E3EEF0 | 正文與表標、card.default | 4.5 | 13.21 | PASS |
| light | text.primary | surface.primary | #13262E | #FFFFFF | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 15.62 | PASS |
| light | text.secondary | action.secondary.active | #394F59 | #C9E0E4 | input.active 輔助文字 | 4.5 | 6.27 | PASS |
| light | text.secondary | action.secondary.fill | #394F59 | #E9F3F5 | input.focusVisible 輔助文字 | 4.5 | 7.63 | PASS |
| light | text.secondary | action.secondary.hover | #394F59 | #D9E9EC | input.hover 輔助文字 | 4.5 | 6.90 | PASS |
| light | text.secondary | background.primary | #394F59 | #EDF3F5 | 圖說、腳註、來源 | 4.5 | 7.69 | PASS |
| light | text.secondary | surface.elevated | #394F59 | #E3EEF0 | 圖說、腳註、來源、badge.default | 4.5 | 7.29 | PASS |
| light | text.secondary | surface.primary | #394F59 | #FFFFFF | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 8.62 | PASS |
| light | tooltip.border | surface.primary | #58737C | #FFFFFF | tooltip.default 邊界 | 3 | 5.05 | PASS |
| light | tooltip.border | tooltip.surface | #58737C | #E3EEF0 | tooltip.default 邊界 | 3 | 4.27 | PASS |
| light | tooltip.text | tooltip.surface | #13262E | #E3EEF0 | tooltip.default | 4.5 | 13.21 | PASS |
| light | semantic.negative | background.primary | #982F3F | #EDF3F5 | input.error、input.errorFocusVisible 外側邊界 | 3 | 6.66 | PASS |
| light | semantic.negative | surface.elevated | #982F3F | #E3EEF0 | input.error、input.errorFocusVisible 外側邊界 | 3 | 6.31 | PASS |
| light | tooltip.border | background.primary | #58737C | #EDF3F5 | tooltip.default 外側邊界 | 3 | 4.51 | PASS |
| light | tooltip.border | surface.elevated | #58737C | #E3EEF0 | tooltip.default 外側邊界 | 3 | 4.27 | PASS |
| dark | accent.primary | background.primary | #94DDE2 | #101E25 | 連結及各態 | 4.5 | 11.10 | PASS |
| dark | accent.primary | surface.elevated | #94DDE2 | #203641 | 連結及各態 | 4.5 | 8.23 | PASS |
| dark | accent.primary | surface.primary | #94DDE2 | #182A33 | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 9.66 | PASS |
| dark | action.primary.active | background.primary | #C7F3F4 | #101E25 | primaryButton.active 填面外界 | 3 | 14.22 | PASS |
| dark | action.primary.active | surface.elevated | #C7F3F4 | #203641 | primaryButton.active 填面外界 | 3 | 10.54 | PASS |
| dark | action.primary.active | surface.primary | #C7F3F4 | #182A33 | primaryButton.active 填面外界 | 3 | 12.38 | PASS |
| dark | action.primary.fill | background.primary | #A1E4E8 | #101E25 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 11.97 | PASS |
| dark | action.primary.fill | surface.elevated | #A1E4E8 | #203641 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.87 | PASS |
| dark | action.primary.fill | surface.primary | #A1E4E8 | #182A33 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 10.42 | PASS |
| dark | action.primary.hover | background.primary | #B3EDF0 | #101E25 | primaryButton.hover 填面外界 | 3 | 13.20 | PASS |
| dark | action.primary.hover | surface.elevated | #B3EDF0 | #203641 | primaryButton.hover 填面外界 | 3 | 9.78 | PASS |
| dark | action.primary.hover | surface.primary | #B3EDF0 | #182A33 | primaryButton.hover 填面外界 | 3 | 11.49 | PASS |
| dark | action.primary.text | action.primary.active | #102930 | #C7F3F4 | primaryButton.active | 4.5 | 12.70 | PASS |
| dark | action.primary.text | action.primary.fill | #102930 | #A1E4E8 | primaryButton.default、primaryButton.focusVisible | 4.5 | 10.69 | PASS |
| dark | action.primary.text | action.primary.hover | #102930 | #B3EDF0 | primaryButton.hover | 4.5 | 11.79 | PASS |
| dark | border.control | action.secondary.active | #9CABB0 | #325460 | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.45 | PASS |
| dark | border.control | action.secondary.fill | #9CABB0 | #203843 | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 5.19 | PASS |
| dark | border.control | action.secondary.hover | #9CABB0 | #284653 | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 4.24 | PASS |
| dark | border.control | background.primary | #9CABB0 | #101E25 | 控制邊界／必要外框 | 3 | 7.18 | PASS |
| dark | border.control | state.selected.fill | #9CABB0 | #294853 | tab.selected 邊界 | 3 | 4.13 | PASS |
| dark | border.control | surface.elevated | #9CABB0 | #203641 | 控制邊界／必要外框 | 3 | 5.32 | PASS |
| dark | border.control | surface.primary | #9CABB0 | #182A33 | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 6.25 | PASS |
| dark | border.subtle | background.primary | #3B535C | #101E25 | 裝飾分隔 | — | 2.09 | NOT_APPLICABLE |
| dark | border.subtle | surface.elevated | #3B535C | #203641 | 裝飾分隔、card.default 裝飾分隔 | — | 1.55 | NOT_APPLICABLE |
| dark | border.subtle | surface.primary | #3B535C | #182A33 | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.82 | NOT_APPLICABLE |
| dark | chart.grid | chart.surface | #3B535C | #182A33 | chartContainer.default 裝飾格線、裝飾格線 | — | 1.82 | NOT_APPLICABLE |
| dark | chart.reference | chart.surface | #9CABB0 | #182A33 | chartContainer.default 標記、有意義的基線 | 3 | 6.25 | PASS |
| dark | chart.text | chart.surface | #EAF7F8 | #182A33 | chartContainer.default | 4.5 | 13.51 | PASS |
| dark | focus.indicator | background.primary | #94DDE2 | #101E25 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 11.10 | PASS |
| dark | focus.indicator | state.selected.fill | #94DDE2 | #294853 | tab.selected 標記、dataTable.selected 標記 | 3 | 6.38 | PASS |
| dark | focus.indicator | surface.elevated | #94DDE2 | #203641 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 8.23 | PASS |
| dark | focus.indicator | surface.primary | #94DDE2 | #182A33 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 9.66 | PASS |
| dark | semantic.information | surface.elevated | #B6D5FF | #203641 | badge.information | 4.5 | 8.38 | PASS |
| dark | semantic.negative | surface.elevated | #FFBAC4 | #203641 | badge.negative | 4.5 | 7.85 | PASS |
| dark | semantic.negative | surface.primary | #FFBAC4 | #182A33 | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 9.22 | PASS |
| dark | semantic.negative | surface.primary | #FFBAC4 | #182A33 | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 9.22 | PASS |
| dark | semantic.positive | surface.elevated | #A4E1C5 | #203641 | badge.positive | 4.5 | 8.50 | PASS |
| dark | semantic.warning | surface.elevated | #F7D896 | #203641 | badge.warning | 4.5 | 9.14 | PASS |
| dark | state.disabled.text | state.disabled.fill | #AABFC3 | #293B43 | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 6.08 | NOT_APPLICABLE |
| dark | text.primary | action.secondary.active | #EAF7F8 | #325460 | secondaryButton.active、input.active、tab.active | 4.5 | 7.45 | PASS |
| dark | text.primary | action.secondary.fill | #EAF7F8 | #203843 | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 11.22 | PASS |
| dark | text.primary | action.secondary.hover | #EAF7F8 | #284653 | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 9.16 | PASS |
| dark | text.primary | background.primary | #EAF7F8 | #101E25 | 正文與表標 | 4.5 | 15.52 | PASS |
| dark | text.primary | state.selected.fill | #EAF7F8 | #294853 | tab.selected、dataTable.selected | 4.5 | 8.93 | PASS |
| dark | text.primary | surface.elevated | #EAF7F8 | #203641 | 正文與表標、card.default | 4.5 | 11.50 | PASS |
| dark | text.primary | surface.primary | #EAF7F8 | #182A33 | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 13.51 | PASS |
| dark | text.secondary | action.secondary.active | #B9CED2 | #325460 | input.active 輔助文字 | 4.5 | 4.98 | PASS |
| dark | text.secondary | action.secondary.fill | #B9CED2 | #203843 | input.focusVisible 輔助文字 | 4.5 | 7.51 | PASS |
| dark | text.secondary | action.secondary.hover | #B9CED2 | #284653 | input.hover 輔助文字 | 4.5 | 6.13 | PASS |
| dark | text.secondary | background.primary | #B9CED2 | #101E25 | 圖說、腳註、來源 | 4.5 | 10.39 | PASS |
| dark | text.secondary | surface.elevated | #B9CED2 | #203641 | 圖說、腳註、來源、badge.default | 4.5 | 7.70 | PASS |
| dark | text.secondary | surface.primary | #B9CED2 | #182A33 | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 9.04 | PASS |
| dark | tooltip.border | surface.primary | #9CABB0 | #182A33 | tooltip.default 邊界 | 3 | 6.25 | PASS |
| dark | tooltip.border | tooltip.surface | #9CABB0 | #203641 | tooltip.default 邊界 | 3 | 5.32 | PASS |
| dark | tooltip.text | tooltip.surface | #EAF7F8 | #203641 | tooltip.default | 4.5 | 11.50 | PASS |
| dark | semantic.negative | background.primary | #FFBAC4 | #101E25 | input.error、input.errorFocusVisible 外側邊界 | 3 | 10.59 | PASS |
| dark | semantic.negative | surface.elevated | #FFBAC4 | #203641 | input.error、input.errorFocusVisible 外側邊界 | 3 | 7.85 | PASS |
| dark | tooltip.border | background.primary | #9CABB0 | #101E25 | tooltip.default 外側邊界 | 3 | 7.18 | PASS |
| dark | tooltip.border | surface.elevated | #9CABB0 | #203641 | tooltip.default 外側邊界 | 3 | 5.32 | PASS |

複合選取及焦點使用既有 `text.primary / state.selected.fill`、`focus.indicator / state.selected.fill`、頁籤的 `border.control / state.selected.fill`，以及外環對三種核准宿主的配對。焦點環兩邊使用同一實底。影像、半透明、漸層、跨宿主及動畫中間色合成仍 UNVERIFIED。
