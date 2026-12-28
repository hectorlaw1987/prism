# Raycast 操作紀錄

研究在首頁 1440×900、DPR 1 進行。

| 行為 | 錄得結果 |
|---|---|
| 指標懸停 | 取樣顏色與 transform 在前後相同，CSS duration 為 0.2s，無法以此確認實際動效。 duration 屬 computed CSS 宣告，不是影片或事件測出的效果。 |
| Tab 焦點 | DOM activeElement 由 BODY 變 A；不代表全站鍵盤路徑均通過。 |
| 捲動 | 初始 0，完成 760 CSS px。原始 JSON 含前、中、後狀態與 performance 時鐘。 [截圖](EVIDENCE_INDEX.md#pt02-c01-scroll)。 |
| 減少動態 | 減少動態模擬的後續取樣停在 760 px，原因未核實。 兩組起點不同，未作等價比較或站點符合性判定。 |

[原始 runtime 紀錄](measurements/PT02-C01-INTERACTION.json)。事件使用文件 performance.timeOrigin，加上 event.timeStamp 可對齊此瀏覽工作階段。elapsed 是瀏覽器事件提供的值；未接收到事件的動畫實際 duration 為 NOT_AVAILABLE。點擊、離開的完整連續動畫及真機操作未測。
