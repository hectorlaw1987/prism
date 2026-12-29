# 核准 sRGB 配對
PROPOSED。依線性化 sRGB 相對亮度，以未四捨五入比值判定。一般文字 4.5:1，大字 3:1（本表實底正文門檻亦涵蓋大字），必要非文字標記 3:1。裝飾邊界與停用僅限其語義範圍。三種外環宿主與 3D.1 相同，必須有間隙。
| 主題 | 前景 color.* | 背景 color.* | 前景色 | 背景色 | 用途 | 門檻 | 比值 | 結果 |
|---|---|---|---|---|---|---|---|---|
| light | accent.primary | background.primary | #804025 | #FFF6EB | 連結及各態 | 4.5 | 7.33 | PASS |
| light | accent.primary | surface.elevated | #804025 | #F7EBDB | 連結及各態 | 4.5 | 6.67 | PASS |
| light | accent.primary | surface.primary | #804025 | #FFFDF4 | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 7.70 | PASS |
| light | action.primary.active | background.primary | #572615 | #FFF6EB | primaryButton.active 填面外界 | 3 | 11.59 | PASS |
| light | action.primary.active | surface.elevated | #572615 | #F7EBDB | primaryButton.active 填面外界 | 3 | 10.55 | PASS |
| light | action.primary.active | surface.primary | #572615 | #FFFDF4 | primaryButton.active 填面外界 | 3 | 12.17 | PASS |
| light | action.primary.fill | background.primary | #793B23 | #FFF6EB | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 7.97 | PASS |
| light | action.primary.fill | surface.elevated | #793B23 | #F7EBDB | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 7.25 | PASS |
| light | action.primary.fill | surface.primary | #793B23 | #FFFDF4 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.37 | PASS |
| light | action.primary.hover | background.primary | #69301B | #FFF6EB | primaryButton.hover 填面外界 | 3 | 9.63 | PASS |
| light | action.primary.hover | surface.elevated | #69301B | #F7EBDB | primaryButton.hover 填面外界 | 3 | 8.76 | PASS |
| light | action.primary.hover | surface.primary | #69301B | #FFFDF4 | primaryButton.hover 填面外界 | 3 | 10.11 | PASS |
| light | action.primary.text | action.primary.active | #FFFFFB | #572615 | primaryButton.active | 4.5 | 12.37 | PASS |
| light | action.primary.text | action.primary.fill | #FFFFFB | #793B23 | primaryButton.default、primaryButton.focusVisible | 4.5 | 8.51 | PASS |
| light | action.primary.text | action.primary.hover | #FFFFFB | #69301B | primaryButton.hover | 4.5 | 10.27 | PASS |
| light | border.control | action.secondary.active | #7B6954 | #E7D0B6 | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.53 | PASS |
| light | border.control | action.secondary.fill | #7B6954 | #FAEAD7 | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 4.46 | PASS |
| light | border.control | action.secondary.hover | #7B6954 | #F1DDC7 | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 3.99 | PASS |
| light | border.control | background.primary | #7B6954 | #FFF6EB | 控制邊界／必要外框 | 3 | 4.92 | PASS |
| light | border.control | state.selected.fill | #7B6954 | #F4DCC6 | tab.selected 邊界 | 3 | 3.98 | PASS |
| light | border.control | surface.elevated | #7B6954 | #F7EBDB | 控制邊界／必要外框 | 3 | 4.48 | PASS |
| light | border.control | surface.primary | #7B6954 | #FFFDF4 | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 5.16 | PASS |
| light | border.subtle | background.primary | #D7C8B1 | #FFF6EB | 裝飾分隔 | — | 1.54 | NOT_APPLICABLE |
| light | border.subtle | surface.elevated | #D7C8B1 | #F7EBDB | 裝飾分隔、card.default 裝飾分隔 | — | 1.40 | NOT_APPLICABLE |
| light | border.subtle | surface.primary | #D7C8B1 | #FFFDF4 | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.61 | NOT_APPLICABLE |
| light | chart.grid | chart.surface | #D7C8B1 | #FFFDF4 | chartContainer.default 裝飾格線、裝飾格線 | — | 1.61 | NOT_APPLICABLE |
| light | chart.reference | chart.surface | #7B6954 | #FFFDF4 | chartContainer.default 標記、有意義的基線 | 3 | 5.16 | PASS |
| light | chart.text | chart.surface | #2E2318 | #FFFDF4 | chartContainer.default | 4.5 | 15.05 | PASS |
| light | focus.indicator | background.primary | #804025 | #FFF6EB | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 7.33 | PASS |
| light | focus.indicator | state.selected.fill | #804025 | #F4DCC6 | tab.selected 標記、dataTable.selected 標記 | 3 | 5.94 | PASS |
| light | focus.indicator | surface.elevated | #804025 | #F7EBDB | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 6.67 | PASS |
| light | focus.indicator | surface.primary | #804025 | #FFFDF4 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 7.70 | PASS |
| light | semantic.information | surface.elevated | #274F63 | #F7EBDB | badge.information | 4.5 | 7.49 | PASS |
| light | semantic.negative | surface.elevated | #94291B | #F7EBDB | badge.negative | 4.5 | 6.89 | PASS |
| light | semantic.negative | surface.primary | #94291B | #FFFDF4 | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 7.95 | PASS |
| light | semantic.negative | surface.primary | #94291B | #FFFDF4 | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 7.95 | PASS |
| light | semantic.positive | surface.elevated | #2E6145 | #F7EBDB | badge.positive | 4.5 | 6.13 | PASS |
| light | semantic.warning | surface.elevated | #764A08 | #F7EBDB | badge.warning | 4.5 | 6.49 | PASS |
| light | state.disabled.text | state.disabled.fill | #7B6D5D | #EBDECE | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 3.79 | NOT_APPLICABLE |
| light | text.primary | action.secondary.active | #2E2318 | #E7D0B6 | secondaryButton.active、input.active、tab.active | 4.5 | 10.29 | PASS |
| light | text.primary | action.secondary.fill | #2E2318 | #FAEAD7 | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 13.01 | PASS |
| light | text.primary | action.secondary.hover | #2E2318 | #F1DDC7 | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 11.61 | PASS |
| light | text.primary | background.primary | #2E2318 | #FFF6EB | 正文與表標 | 4.5 | 14.33 | PASS |
| light | text.primary | state.selected.fill | #2E2318 | #F4DCC6 | tab.selected、dataTable.selected | 4.5 | 11.61 | PASS |
| light | text.primary | surface.elevated | #2E2318 | #F7EBDB | 正文與表標、card.default | 4.5 | 13.04 | PASS |
| light | text.primary | surface.primary | #2E2318 | #FFFDF4 | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 15.05 | PASS |
| light | text.secondary | action.secondary.active | #5B4D3D | #E7D0B6 | input.active 輔助文字 | 4.5 | 5.48 | PASS |
| light | text.secondary | action.secondary.fill | #5B4D3D | #FAEAD7 | input.focusVisible 輔助文字 | 4.5 | 6.92 | PASS |
| light | text.secondary | action.secondary.hover | #5B4D3D | #F1DDC7 | input.hover 輔助文字 | 4.5 | 6.18 | PASS |
| light | text.secondary | background.primary | #5B4D3D | #FFF6EB | 圖說、腳註、來源 | 4.5 | 7.63 | PASS |
| light | text.secondary | surface.elevated | #5B4D3D | #F7EBDB | 圖說、腳註、來源、badge.default | 4.5 | 6.94 | PASS |
| light | text.secondary | surface.primary | #5B4D3D | #FFFDF4 | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 8.01 | PASS |
| light | tooltip.border | surface.primary | #7B6954 | #FFFDF4 | tooltip.default 邊界 | 3 | 5.16 | PASS |
| light | tooltip.border | tooltip.surface | #7B6954 | #F7EBDB | tooltip.default 邊界 | 3 | 4.48 | PASS |
| light | tooltip.text | tooltip.surface | #2E2318 | #F7EBDB | tooltip.default | 4.5 | 13.04 | PASS |
| light | semantic.negative | background.primary | #94291B | #FFF6EB | input.error、input.errorFocusVisible 外側邊界 | 3 | 7.57 | PASS |
| light | semantic.negative | surface.elevated | #94291B | #F7EBDB | input.error、input.errorFocusVisible 外側邊界 | 3 | 6.89 | PASS |
| light | tooltip.border | background.primary | #7B6954 | #FFF6EB | tooltip.default 外側邊界 | 3 | 4.92 | PASS |
| light | tooltip.border | surface.elevated | #7B6954 | #F7EBDB | tooltip.default 外側邊界 | 3 | 4.48 | PASS |
| dark | accent.primary | background.primary | #FFC79A | #251B12 | 連結及各態 | 4.5 | 11.16 | PASS |
| dark | accent.primary | surface.elevated | #FFC79A | #36291D | 連結及各態 | 4.5 | 9.31 | PASS |
| dark | accent.primary | surface.primary | #FFC79A | #2D2218 | 連結及各態、textLink.default、textLink.hover、textLink.active、textLink.focusVisible | 4.5 | 10.26 | PASS |
| dark | action.primary.active | background.primary | #FFDBBB | #251B12 | primaryButton.active 填面外界 | 3 | 12.94 | PASS |
| dark | action.primary.active | surface.elevated | #FFDBBB | #36291D | primaryButton.active 填面外界 | 3 | 10.79 | PASS |
| dark | action.primary.active | surface.primary | #FFDBBB | #2D2218 | primaryButton.active 填面外界 | 3 | 11.90 | PASS |
| dark | action.primary.fill | background.primary | #FCC097 | #251B12 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 10.55 | PASS |
| dark | action.primary.fill | surface.elevated | #FCC097 | #36291D | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 8.80 | PASS |
| dark | action.primary.fill | surface.primary | #FCC097 | #2D2218 | primaryButton.default 填面外界、primaryButton.focusVisible 填面外界 | 3 | 9.70 | PASS |
| dark | action.primary.hover | background.primary | #FFD2AD | #251B12 | primaryButton.hover 填面外界 | 3 | 12.12 | PASS |
| dark | action.primary.hover | surface.elevated | #FFD2AD | #36291D | primaryButton.hover 填面外界 | 3 | 10.10 | PASS |
| dark | action.primary.hover | surface.primary | #FFD2AD | #2D2218 | primaryButton.hover 填面外界 | 3 | 11.14 | PASS |
| dark | action.primary.text | action.primary.active | #362011 | #FFDBBB | primaryButton.active | 4.5 | 11.74 | PASS |
| dark | action.primary.text | action.primary.fill | #362011 | #FCC097 | primaryButton.default、primaryButton.focusVisible | 4.5 | 9.57 | PASS |
| dark | action.primary.text | action.primary.hover | #362011 | #FFD2AD | primaryButton.hover | 4.5 | 10.99 | PASS |
| dark | border.control | action.secondary.active | #AA9475 | #563A27 | secondaryButton.active 邊界、input.active 邊界、tab.active 邊界 | 3 | 3.55 | PASS |
| dark | border.control | action.secondary.fill | #AA9475 | #3A291B | secondaryButton.default 邊界、secondaryButton.focusVisible 邊界、input.focusVisible 邊界、tab.default 邊界、tab.focusVisible 邊界 | 3 | 4.76 | PASS |
| dark | border.control | action.secondary.hover | #AA9475 | #493325 | secondaryButton.hover 邊界、input.hover 邊界、tab.hover 邊界 | 3 | 4.04 | PASS |
| dark | border.control | background.primary | #AA9475 | #251B12 | 控制邊界／必要外框 | 3 | 5.79 | PASS |
| dark | border.control | state.selected.fill | #AA9475 | #543825 | tab.selected 邊界 | 3 | 3.66 | PASS |
| dark | border.control | surface.elevated | #AA9475 | #36291D | 控制邊界／必要外框 | 3 | 4.83 | PASS |
| dark | border.control | surface.primary | #AA9475 | #2D2218 | 控制邊界／必要外框、secondaryButton.default 邊界、secondaryButton.hover 邊界、secondaryButton.active 邊界、secondaryButton.focusVisible 邊界、input.default 邊界、input.hover 邊界、input.active 邊界、input.focusVisible 邊界、tab.default 邊界、tab.hover 邊界、tab.active 邊界、tab.focusVisible 邊界、tab.selected 邊界 | 3 | 5.32 | PASS |
| dark | border.subtle | background.primary | #5A4834 | #251B12 | 裝飾分隔 | — | 1.94 | NOT_APPLICABLE |
| dark | border.subtle | surface.elevated | #5A4834 | #36291D | 裝飾分隔、card.default 裝飾分隔 | — | 1.62 | NOT_APPLICABLE |
| dark | border.subtle | surface.primary | #5A4834 | #2D2218 | 裝飾分隔、dataTable.default 裝飾分隔 | — | 1.78 | NOT_APPLICABLE |
| dark | chart.grid | chart.surface | #5A4834 | #2D2218 | chartContainer.default 裝飾格線、裝飾格線 | — | 1.78 | NOT_APPLICABLE |
| dark | chart.reference | chart.surface | #AA9475 | #2D2218 | chartContainer.default 標記、有意義的基線 | 3 | 5.32 | PASS |
| dark | chart.text | chart.surface | #FFF5E1 | #2D2218 | chartContainer.default | 4.5 | 14.33 | PASS |
| dark | focus.indicator | background.primary | #FFC79A | #251B12 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 11.16 | PASS |
| dark | focus.indicator | state.selected.fill | #FFC79A | #543825 | tab.selected 標記、dataTable.selected 標記 | 3 | 7.05 | PASS |
| dark | focus.indicator | surface.elevated | #FFC79A | #36291D | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 9.31 | PASS |
| dark | focus.indicator | surface.primary | #FFC79A | #2D2218 | 間隔外環、primaryButton.focusVisible 間隔外環、secondaryButton.focusVisible 間隔外環、textLink.focusVisible 間隔外環、input.focusVisible 間隔外環、tab.focusVisible 間隔外環、dataTable.focusVisible 間隔外環、input.errorFocusVisible 間隔外環 | 3 | 10.26 | PASS |
| dark | semantic.information | surface.elevated | #AFDBF0 | #36291D | badge.information | 4.5 | 9.53 | PASS |
| dark | semantic.negative | surface.elevated | #FFB3A4 | #36291D | badge.negative | 4.5 | 8.20 | PASS |
| dark | semantic.negative | surface.primary | #FFB3A4 | #2D2218 | input.error 邊界、input.error 標記、input.errorFocusVisible 邊界、input.errorFocusVisible 標記 | 3 | 9.04 | PASS |
| dark | semantic.negative | surface.primary | #FFB3A4 | #2D2218 | input.error 錯誤文字、input.errorFocusVisible 錯誤文字 | 4.5 | 9.04 | PASS |
| dark | semantic.positive | surface.elevated | #ACDDBC | #36291D | badge.positive | 4.5 | 9.27 | PASS |
| dark | semantic.warning | surface.elevated | #FCD190 | #36291D | badge.warning | 4.5 | 9.83 | PASS |
| dark | state.disabled.text | state.disabled.fill | #BEA88A | #413223 | primaryButton.disabled、secondaryButton.disabled、input.disabled、tab.disabled | — | 5.37 | NOT_APPLICABLE |
| dark | text.primary | action.secondary.active | #FFF5E1 | #563A27 | secondaryButton.active、input.active、tab.active | 4.5 | 9.56 | PASS |
| dark | text.primary | action.secondary.fill | #FFF5E1 | #3A291B | secondaryButton.default、secondaryButton.focusVisible、input.focusVisible、tab.default、tab.focusVisible | 4.5 | 12.82 | PASS |
| dark | text.primary | action.secondary.hover | #FFF5E1 | #493325 | secondaryButton.hover、input.hover、tab.hover、dataTable.hover | 4.5 | 10.88 | PASS |
| dark | text.primary | background.primary | #FFF5E1 | #251B12 | 正文與表標 | 4.5 | 15.59 | PASS |
| dark | text.primary | state.selected.fill | #FFF5E1 | #543825 | tab.selected、dataTable.selected | 4.5 | 9.85 | PASS |
| dark | text.primary | surface.elevated | #FFF5E1 | #36291D | 正文與表標、card.default | 4.5 | 13.00 | PASS |
| dark | text.primary | surface.primary | #FFF5E1 | #2D2218 | 正文與表標、input.default、dataTable.default、dataTable.focusVisible、input.error、input.errorFocusVisible | 4.5 | 14.33 | PASS |
| dark | text.secondary | action.secondary.active | #D4C0A7 | #563A27 | input.active 輔助文字 | 4.5 | 5.86 | PASS |
| dark | text.secondary | action.secondary.fill | #D4C0A7 | #3A291B | input.focusVisible 輔助文字 | 4.5 | 7.86 | PASS |
| dark | text.secondary | action.secondary.hover | #D4C0A7 | #493325 | input.hover 輔助文字 | 4.5 | 6.67 | PASS |
| dark | text.secondary | background.primary | #D4C0A7 | #251B12 | 圖說、腳註、來源 | 4.5 | 9.56 | PASS |
| dark | text.secondary | surface.elevated | #D4C0A7 | #36291D | 圖說、腳註、來源、badge.default | 4.5 | 7.98 | PASS |
| dark | text.secondary | surface.primary | #D4C0A7 | #2D2218 | 圖說、腳註、來源、input.default 輔助文字 | 4.5 | 8.79 | PASS |
| dark | tooltip.border | surface.primary | #AA9475 | #2D2218 | tooltip.default 邊界 | 3 | 5.32 | PASS |
| dark | tooltip.border | tooltip.surface | #AA9475 | #36291D | tooltip.default 邊界 | 3 | 4.83 | PASS |
| dark | tooltip.text | tooltip.surface | #FFF5E1 | #36291D | tooltip.default | 4.5 | 13.00 | PASS |
| dark | semantic.negative | background.primary | #FFB3A4 | #251B12 | input.error、input.errorFocusVisible 外側邊界 | 3 | 9.83 | PASS |
| dark | semantic.negative | surface.elevated | #FFB3A4 | #36291D | input.error、input.errorFocusVisible 外側邊界 | 3 | 8.20 | PASS |
| dark | tooltip.border | background.primary | #AA9475 | #251B12 | tooltip.default 外側邊界 | 3 | 5.79 | PASS |
| dark | tooltip.border | surface.elevated | #AA9475 | #36291D | tooltip.default 外側邊界 | 3 | 4.83 | PASS |
| light | scene.text | scene.safe | #FFFFFF | #1A1720 | 影像旁的實底遮罩 | 4.5 | 17.69 | PASS |
| dark | scene.text | scene.safe | #FFFFFF | #1A1720 | 影像旁的實底遮罩 | 4.5 | 17.69 | PASS |

**核准合成特例（另計一組 PASS）**：固定不透明底 #40384A、72% 黑色遮罩，在 sRGB 通道合成後約 #121015，白字對比 18.91:1。限定經核對的均勻底色，不能推廣至照片。任意照片、漸層、影格換底和其他透明組合為 UNVERIFIED；場景文字移至 color.scene.safe 實底並用 color.scene.text。固定合成特例的前景限白字；其他前景及互動用途未獲核准。

**宿主契約**。scene.safe 只核准 scene.text（含一般字及大字）。chart.text 及圖表標記用 chart.surface；一般及次文字用表列主題實底。互動控件、焦點外環、錯誤與提示邊界只用各自表列宿主。下列為明色主題禁止用例，列供複核，與核准配對分開計數。

| 禁止前景／scene.safe | sRGB 前景／背景 | 比值 | 該用途門檻 |
|---|---|---:|---:|
| chart.text | #2E2318／#1A1720 | 1.15 | 4.5 |
| text.secondary | #5B4D3D／#1A1720 | 2.17 | 4.5 |
| focus.indicator | #804025／#1A1720 | 2.26 | 3 |
