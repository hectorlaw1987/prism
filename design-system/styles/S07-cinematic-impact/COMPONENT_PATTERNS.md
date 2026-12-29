# 元件與複合狀態

PROPOSED。包含按鈕、連結、卡片、輸入、頁籤、徽章、提示、資料表及圖框。以 DESIGN_TOKENS 的具名狀態為準。連結三態以單線、加粗、雙線分辨，焦點另加環。錯誤有可見文字、圖示、邊界、欄位關聯與 aria-invalid。停用與唯讀分開，唯讀內容保留文字對比。

`tab.selected + focusVisible`、`dataTable.selected + focusVisible` 先解析選取狀態，保留 fg、bg、marker 及適用 border，只從 focusVisible 併入 focus。Tab 保留底線和 aria-selected；可選資料列依角色用 aria-selected 或具名核取方塊。排序顯示方向。 `input.error + focusVisible` 使用 errorFocusVisible 綁定，fg、bg、border、marker、messageFg 及 messageBg 均保留，只加 focus。

外環置於控制或列邊界外，保留間隙，環兩側須是同一核准實底（background.primary、surface.primary、surface.elevated）；錯誤框邊界及提示框同時核對內面與三種外面。文字、標記、選取和外環分別按色表驗收；實際鍵盤與讀屏另測。提示可關閉，必要數值另在圖說或精確值表可見。

場景媒體為可選層。操作區使用個別核准的主題實底，外環沿用上述三種宿主。color.scene.safe 僅配非互動 color.scene.text。圖表、一般文字及控件以獨立不透明區塊承載，與重大限定同場可見。
