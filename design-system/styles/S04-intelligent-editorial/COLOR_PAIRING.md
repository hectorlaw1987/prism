# 核准配色與數學驗證

**PROPOSED**。以下為 PRISM 研究規格。

只核准表中不透明 sRGB 配對及明列宿主。一般文字、圖表標籤、註腳皆用 4.5:1；大型文字沿用此較嚴格配對，目標至少 3:1；有資訊邊界、標記與焦點用 3:1。外側環以間隙與控制或錯誤邊框分開，環兩側使用同一已核准宿主。裝飾結構、語意停用為不適用。透明、圖片疊字、漸層、中間動畫色及無明確背景的合成為 UNVERIFIED，必要資訊移入實底。使用線性化 sRGB 的 0.2126/0.7152/0.0722 加權亮度，以 (L 亮 + 0.05)/(L 暗 + 0.05) 未四捨五入值判定。完整 WCAG 仍須實作稽核。

| 主題 | 前景 | 背景 | 前景色 | 背景色 | 適用 | 門檻 | 比值 | 結果 |
|---|---|---|---|---|---|---|---|---|
| light | accent.primary | background.primary | #7A4029 | #F9F6EF | 連結及各態 | 4.5 | 7.50 | PASS |
| light | accent.primary | surface.elevated | #7A4029 | #F1EBDF | 連結及各態 | 4.5 | 6.82 | PASS |
| light | accent.primary | surface.primary | #7A4029 | #FFFDF8 | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 7.97 | PASS |
| light | action.primary.active | background.primary | #512619 | #F9F6EF | primaryButton.active 填面外界 | 3 | 11.86 | PASS |
| light | action.primary.active | surface.elevated | #512619 | #F1EBDF | primaryButton.active 填面外界 | 3 | 10.78 | PASS |
| light | action.primary.active | surface.primary | #512619 | #FFFDF8 | primaryButton.active 填面外界 | 3 | 12.59 | PASS |
| light | action.primary.fill | background.primary | #733B27 | #F9F6EF | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.16 | PASS |
| light | action.primary.fill | surface.elevated | #733B27 | #F1EBDF | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 7.42 | PASS |
| light | action.primary.fill | surface.primary | #733B27 | #FFFDF8 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.67 | PASS |
| light | action.primary.hover | background.primary | #63301F | #F9F6EF | primaryButton.hover 填面外界 | 3 | 9.86 | PASS |
| light | action.primary.hover | surface.elevated | #63301F | #F1EBDF | primaryButton.hover 填面外界 | 3 | 8.97 | PASS |
| light | action.primary.hover | surface.primary | #63301F | #FFFDF8 | primaryButton.hover 填面外界 | 3 | 10.47 | PASS |
| light | action.primary.text | action.primary.active | #FFFFFF | #512619 | primaryButton.active | 4.5 | 12.80 | PASS |
| light | action.primary.text | action.primary.fill | #FFFFFF | #733B27 | primaryButton.default、primaryButton.focusVisible | 4.5 | 8.81 | PASS |
| light | action.primary.text | action.primary.hover | #FFFFFF | #63301F | primaryButton.hover | 4.5 | 10.64 | PASS |
| light | border.control | action.secondary.active | #756958 | #E1D0BA | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.56 | PASS |
| light | border.control | action.secondary.fill | #756958 | #F4EADB | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 4.50 | PASS |
| light | border.control | action.secondary.hover | #756958 | #EBDDCB | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 4.02 | PASS |
| light | border.control | background.primary | #756958 | #F9F6EF | 控制邊界／必要外框 | 3 | 4.97 | PASS |
| light | border.control | state.selected.fill | #756958 | #EEDCCA | tab.selected 邊界 | 3 | 4.01 | PASS |
| light | border.control | surface.elevated | #756958 | #F1EBDF | 控制邊界／必要外框 | 3 | 4.51 | PASS |
| light | border.control | surface.primary | #756958 | #FFFDF8 | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 5.27 | PASS |
| light | border.subtle | background.primary | #D1C8B5 | #F9F6EF | 裝飾分隔 | — | 1.54 | NOT_APPLICABLE |
| light | border.subtle | surface.elevated | #D1C8B5 | #F1EBDF | 裝飾分隔、card.default 裝飾分隔 | — | 1.40 | NOT_APPLICABLE |
| light | border.subtle | surface.primary | #D1C8B5 | #FFFDF8 | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.63 | NOT_APPLICABLE |
| light | chart.grid | chart.surface | #D1C8B5 | #FFFDF8 | chartContainer.default 裝飾格線、裝飾格線 | — | 1.63 | NOT_APPLICABLE |
| light | chart.reference | chart.surface | #756958 | #FFFDF8 | chartContainer.default 標記、有意義的基線 | 3 | 5.27 | PASS |
| light | chart.text | chart.surface | #28231C | #FFFDF8 | chartContainer.default | 4.5 | 15.33 | PASS |
| light | focus.indicator | background.primary | #7A4029 | #F9F6EF | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 7.50 | PASS |
| light | focus.indicator | state.selected.fill | #7A4029 | #EEDCCA | tab.selected 標記、dataTable.selected 標記 | 3 | 6.06 | PASS |
| light | focus.indicator | surface.elevated | #7A4029 | #F1EBDF | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 6.82 | PASS |
| light | focus.indicator | surface.primary | #7A4029 | #FFFDF8 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 7.97 | PASS |
| light | semantic.information | surface.elevated | #214F67 | #F1EBDF | badge.information | 4.5 | 7.44 | PASS |
| light | semantic.negative | surface.elevated | #8E291F | #F1EBDF | badge.negative | 4.5 | 7.11 | PASS |
| light | semantic.negative | surface.primary | #8E291F | #FFFDF8 | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 8.31 | PASS |
| light | semantic.negative | surface.primary | #8E291F | #FFFDF8 | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 8.31 | PASS |
| light | semantic.positive | surface.elevated | #286149 | #F1EBDF | badge.positive | 4.5 | 6.11 | PASS |
| light | semantic.warning | surface.elevated | #704A0C | #F1EBDF | badge.warning | 4.5 | 6.62 | PASS |
| light | state.disabled.text | state.disabled.fill | #756D61 | #E5DED2 | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 3.82 | NOT_APPLICABLE |
| light | text.primary | action.secondary.active | #28231C | #E1D0BA | secondaryButton.active、input.active、tab.active | 4.5 | 10.34 | PASS |
| light | text.primary | action.secondary.fill | #28231C | #F4EADB | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 13.09 | PASS |
| light | text.primary | action.secondary.hover | #28231C | #EBDDCB | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 11.68 | PASS |
| light | text.primary | background.primary | #28231C | #F9F6EF | 正文與表標 | 4.5 | 14.44 | PASS |
| light | text.primary | state.selected.fill | #28231C | #EEDCCA | tab.selected、dataTable.selected | 4.5 | 11.67 | PASS |
| light | text.primary | surface.elevated | #28231C | #F1EBDF | 正文與表標、card.default | 4.5 | 13.13 | PASS |
| light | text.primary | surface.primary | #28231C | #FFFDF8 | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 15.33 | PASS |
| light | text.secondary | action.secondary.active | #554D41 | #E1D0BA | input.active 輔助文字 | 4.5 | 5.52 | PASS |
| light | text.secondary | action.secondary.fill | #554D41 | #F4EADB | input.focusVisible 輔助文字 | 4.5 | 6.99 | PASS |
| light | text.secondary | action.secondary.hover | #554D41 | #EBDDCB | input.hover 輔助文字 | 4.5 | 6.23 | PASS |
| light | text.secondary | background.primary | #554D41 | #F9F6EF | 圖說、腳註、來源 | 4.5 | 7.71 | PASS |
| light | text.secondary | surface.elevated | #554D41 | #F1EBDF | 圖說、腳註、來源、badge.default | 4.5 | 7.01 | PASS |
| light | text.secondary | surface.primary | #554D41 | #FFFDF8 | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 8.18 | PASS |
| light | tooltip.border | surface.primary | #756958 | #FFFDF8 | tooltip.default 邊界 | 3 | 5.27 | PASS |
| light | tooltip.border | tooltip.surface | #756958 | #F1EBDF | tooltip.default 邊界 | 3 | 4.51 | PASS |
| light | tooltip.text | tooltip.surface | #28231C | #F1EBDF | tooltip.default | 4.5 | 13.13 | PASS |
| light | semantic.negative | background.primary | #8E291F | #F9F6EF | input.error、input.errorFocusVisible 外側邊界 | 3 | 7.82 | PASS |
| light | semantic.negative | surface.elevated | #8E291F | #F1EBDF | input.error、input.errorFocusVisible 外側邊界 | 3 | 7.11 | PASS |
| light | tooltip.border | background.primary | #756958 | #F9F6EF | tooltip.default 外側邊界 | 3 | 4.97 | PASS |
| light | tooltip.border | surface.elevated | #756958 | #F1EBDF | tooltip.default 外側邊界 | 3 | 4.51 | PASS |
| dark | accent.primary | background.primary | #FFC79E | #1F1B16 | 連結及各態 | 4.5 | 11.34 | PASS |
| dark | accent.primary | surface.elevated | #FFC79E | #302921 | 連結及各態 | 4.5 | 9.50 | PASS |
| dark | accent.primary | surface.primary | #FFC79E | #27221C | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 10.45 | PASS |
| dark | action.primary.active | background.primary | #FFDBBF | #1F1B16 | primaryButton.active 填面外界 | 3 | 13.16 | PASS |
| dark | action.primary.active | surface.elevated | #FFDBBF | #302921 | primaryButton.active 填面外界 | 3 | 11.02 | PASS |
| dark | action.primary.active | surface.primary | #FFDBBF | #27221C | primaryButton.active 填面外界 | 3 | 12.12 | PASS |
| dark | action.primary.fill | background.primary | #F6C09B | #1F1B16 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 10.54 | PASS |
| dark | action.primary.fill | surface.elevated | #F6C09B | #302921 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.83 | PASS |
| dark | action.primary.fill | surface.primary | #F6C09B | #27221C | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 9.71 | PASS |
| dark | action.primary.hover | background.primary | #FFD2B1 | #1F1B16 | primaryButton.hover 填面外界 | 3 | 12.31 | PASS |
| dark | action.primary.hover | surface.elevated | #FFD2B1 | #302921 | primaryButton.hover 填面外界 | 3 | 10.31 | PASS |
| dark | action.primary.hover | surface.primary | #FFD2B1 | #27221C | primaryButton.hover 填面外界 | 3 | 11.34 | PASS |
| dark | action.primary.text | action.primary.active | #302015 | #FFDBBF | primaryButton.active | 4.5 | 12.01 | PASS |
| dark | action.primary.text | action.primary.fill | #302015 | #F6C09B | primaryButton.default、primaryButton.focusVisible | 4.5 | 9.63 | PASS |
| dark | action.primary.text | action.primary.hover | #302015 | #FFD2B1 | primaryButton.hover | 4.5 | 11.25 | PASS |
| dark | border.control | action.secondary.active | #A49479 | #503A2B | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.58 | PASS |
| dark | border.control | action.secondary.fill | #A49479 | #34291F | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 4.78 | PASS |
| dark | border.control | action.secondary.hover | #A49479 | #433329 | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 4.07 | PASS |
| dark | border.control | background.primary | #A49479 | #1F1B16 | 控制邊界／必要外框 | 3 | 5.78 | PASS |
| dark | border.control | state.selected.fill | #A49479 | #4E3829 | tab.selected 邊界 | 3 | 3.69 | PASS |
| dark | border.control | surface.elevated | #A49479 | #302921 | 控制邊界／必要外框 | 3 | 4.84 | PASS |
| dark | border.control | surface.primary | #A49479 | #27221C | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 5.32 | PASS |
| dark | border.subtle | background.primary | #544838 | #1F1B16 | 裝飾分隔 | — | 1.92 | NOT_APPLICABLE |
| dark | border.subtle | surface.elevated | #544838 | #302921 | 裝飾分隔、card.default 裝飾分隔 | — | 1.61 | NOT_APPLICABLE |
| dark | border.subtle | surface.primary | #544838 | #27221C | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.77 | NOT_APPLICABLE |
| dark | chart.grid | chart.surface | #544838 | #27221C | chartContainer.default 裝飾格線、裝飾格線 | — | 1.77 | NOT_APPLICABLE |
| dark | chart.reference | chart.surface | #A49479 | #27221C | chartContainer.default 標記、有意義的基線 | 3 | 5.32 | PASS |
| dark | chart.text | chart.surface | #FFF5E5 | #27221C | chartContainer.default | 4.5 | 14.60 | PASS |
| dark | focus.indicator | background.primary | #FFC79E | #1F1B16 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 11.34 | PASS |
| dark | focus.indicator | state.selected.fill | #FFC79E | #4E3829 | tab.selected 標記、dataTable.selected 標記 | 3 | 7.24 | PASS |
| dark | focus.indicator | surface.elevated | #FFC79E | #302921 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 9.50 | PASS |
| dark | focus.indicator | surface.primary | #FFC79E | #27221C | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 10.45 | PASS |
| dark | semantic.information | surface.elevated | #A9DBF4 | #302921 | badge.information | 4.5 | 9.64 | PASS |
| dark | semantic.negative | surface.elevated | #FFB3A8 | #302921 | badge.negative | 4.5 | 8.37 | PASS |
| dark | semantic.negative | surface.primary | #FFB3A8 | #27221C | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 9.21 | PASS |
| dark | semantic.negative | surface.primary | #FFB3A8 | #27221C | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 9.21 | PASS |
| dark | semantic.positive | surface.elevated | #A6DDC0 | #302921 | badge.positive | 4.5 | 9.37 | PASS |
| dark | semantic.warning | surface.elevated | #F6D194 | #302921 | badge.warning | 4.5 | 9.88 | PASS |
| dark | state.disabled.text | state.disabled.fill | #B8A88E | #3B3227 | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 5.40 | NOT_APPLICABLE |
| dark | text.primary | action.secondary.active | #FFF5E5 | #503A2B | secondaryButton.active、input.active、tab.active | 4.5 | 9.81 | PASS |
| dark | text.primary | action.secondary.fill | #FFF5E5 | #34291F | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 13.11 | PASS |
| dark | text.primary | action.secondary.hover | #FFF5E5 | #433329 | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 11.15 | PASS |
| dark | text.primary | background.primary | #FFF5E5 | #1F1B16 | 正文與表標 | 4.5 | 15.85 | PASS |
| dark | text.primary | state.selected.fill | #FFF5E5 | #4E3829 | tab.selected、dataTable.selected | 4.5 | 10.12 | PASS |
| dark | text.primary | surface.elevated | #FFF5E5 | #302921 | 正文與表標、card.default | 4.5 | 13.27 | PASS |
| dark | text.primary | surface.primary | #FFF5E5 | #27221C | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 14.60 | PASS |
| dark | text.secondary | action.secondary.active | #CEC0AB | #503A2B | input.active 輔助文字 | 4.5 | 5.93 | PASS |
| dark | text.secondary | action.secondary.fill | #CEC0AB | #34291F | input.focusVisible 輔助文字 | 4.5 | 7.92 | PASS |
| dark | text.secondary | action.secondary.hover | #CEC0AB | #433329 | input.hover 輔助文字 | 4.5 | 6.74 | PASS |
| dark | text.secondary | background.primary | #CEC0AB | #1F1B16 | 圖說、腳註、來源 | 4.5 | 9.58 | PASS |
| dark | text.secondary | surface.elevated | #CEC0AB | #302921 | 圖說、腳註、來源、badge.default | 4.5 | 8.02 | PASS |
| dark | text.secondary | surface.primary | #CEC0AB | #27221C | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 8.82 | PASS |
| dark | tooltip.border | surface.primary | #A49479 | #27221C | tooltip.default 邊界 | 3 | 5.32 | PASS |
| dark | tooltip.border | tooltip.surface | #A49479 | #302921 | tooltip.default 邊界 | 3 | 4.84 | PASS |
| dark | tooltip.text | tooltip.surface | #FFF5E5 | #302921 | tooltip.default | 4.5 | 13.27 | PASS |
| dark | semantic.negative | background.primary | #FFB3A8 | #1F1B16 | input.error、input.errorFocusVisible 外側邊界 | 3 | 10.00 | PASS |
| dark | semantic.negative | surface.elevated | #FFB3A8 | #302921 | input.error、input.errorFocusVisible 外側邊界 | 3 | 8.37 | PASS |
| dark | tooltip.border | background.primary | #A49479 | #1F1B16 | tooltip.default 外側邊界 | 3 | 5.78 | PASS |
| dark | tooltip.border | surface.elevated | #A49479 | #302921 | tooltip.default 外側邊界 | 3 | 4.84 | PASS |

複合選取及焦點使用既有 `text.primary / state.selected.fill`、`focus.indicator / state.selected.fill`、頁籤的 `border.control / state.selected.fill`，以及外環對三種核准宿主的配對。焦點環兩邊使用同一實底。影像、半透明、漸層、跨宿主及動畫中間色合成仍 UNVERIFIED。
