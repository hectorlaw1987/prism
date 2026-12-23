# DS02 互動紀錄

## DS02-C03　從研究流程切換至生成文章

桌面 1440 × 900，頁首點側邊切換。

| 階段 | OBSERVED |
|---|---|
| Before | 米黃色流程面板與 Read Claude’s story 按鈕可見。 [DS02-C03-BEFORE](EVIDENCE_INDEX.md#ds02-c03-before) |
| During | 點擊後，按鈕轉為 See the process，兩側內容同時出現在過渡畫面。瀏覽器暴露兩個 running 效果。 [DS02-C03-DURING](EVIDENCE_INDEX.md#ds02-c03-during) |
| After | 深底故事、成品標題與切回入口可見。當次沒有仍在執行的取樣動畫。 [DS02-C03-AFTER](EVIDENCE_INDEX.md#ds02-c03-after) |

**MEASURED**：過渡中 `document.getAnimations()` 取樣讀出 500 ms ease-in-out 與 300 ms ease，無需以截圖時間估算。屬該幀讀到的兩項效果，未逐一追查至 CSS 選擇器。**DOCUMENTED**：出版者提示可用方向鍵切換。未用於全頁焦點／讀屏測試。

## 同站其他觀察

| 案例 | OBSERVED | 仍待查核 |
|---|---|---|
| DS02-C01 | 移動至比較段落後取得 Flip coin、兩張初始圖及 Reset。窄畫面改為堆疊。 | 捲動步驟的觸發位置、圖表動畫曲線、下注控件的鍵盤與狀態回復。 |
| DS02-C02 | 點 View Population 進入主畫面，各尺寸可見日期和導覽，行動顯示 2015；桌面可見縮放與方位。 | WebGL 相容、長按／手勢鍵盤等價、所有導覽站點與飛行動畫時間。 |
| DS02-C03 | 完成桌面面板切換；平板和手機已看過入口。 | 逐步檢查切換後焦點、歷史導覽、方向鍵及減少動態。 |
