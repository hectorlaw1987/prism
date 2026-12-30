# 宿主表面與配對

以 `color.background.primary`、`color.surface.primary`、`color.surface.elevated` 作為各風格明暗的標準不透明外宿主。表列外宿主是必須搭配相應角色及配對的候選。組合、焦點邊緣、局部材質及外層實際相鄰色仍須查核。

| 宿主規則 | 家族 | 內面與外面 |
|---|---|---|
| filledControl | primaryButton | 文字對動作填色。啟用時把填色當必要外界，對每個可用外宿主驗 3:1。 |
| borderedControl | secondaryButton、tab | 文字對當前狀態底；邊界同時對內填面與外宿主驗 3:1。tab 的選取 marker 對選取底。 |
| link | link | CP06 綁定的直接宿主為 surface.primary；前景及外環對此面。若放在其他實底，建立明確適用的實際前景／宿主及兩側焦點配對。 |
| group | card、badge | 提升表面承載內容，容器用結構分組。裝飾 separator 不負責辨認操作。 |
| input | input | 文字對欄位底。邊界對欄位底及標準外宿主各驗 3:1。一般提示對自身實底。錯誤圖示及文字在 messageBg 或核准 surface.primary；錯誤框仍獨立驗欄位內外。 |
| tooltip | tooltip | 使用 tooltip.surface、tooltip.text、tooltip.border。提示邊界對內面與三個核准外宿主。 |
| table | dataTable | 比較文字對當前列底、選取標記對選取底。表格外框及欄列關聯依結構保留。 |
| chart | chartContainer | 文字、註釋與參考標記使用 chart.surface。量尺、標籤及圖例文字依 4.5:1，具意義的標記及參考線依 3:1。 |

焦點環內側的間隙及環外相鄰區均以同一個核准、不透明宿主著色。環色分別對兩側驗 3:1；焦點近貼元件填面時該面就是內宿主，須重新核對相鄰色及幾何後才可啟用。多宿主、裁切與遮擋需要實際測試。刪去邊界、縮窄環或改用動態之前，先核對等價辨認路徑。

一般文字 4.5:1，大字最低 3:1（18 pt 一般或 14 pt 粗字），必要非文字 3:1。元件盤點採 4.5:1 核對所有文字，包括圖表標籤及附註。以未四捨五入的線性 sRGB 相對亮度比判斷。真正停用控件及純裝飾線的相應門檻可列不適用，唯讀內容、原因及仍需理解的資料按普通文字檢查。

S07 的 `color.scene.safe` 只與 `color.scene.text` 構成核准場景文字配對。控件、提示、圖表及焦點置於各自核准的實底。原研究在固定均勻底色與遮罩下有一組已核准的白字特例，任意影像、漸層、跨影格及未知透明合成均為 UNVERIFIED。必要文字移入核准實底。S06 的專用圖色仍限 S06 圖表分析用途，十家族的共享綁定暫無此組擴充槽。移植或新增用途需有明確動機、同主題角色及實測配對。

[明暗逐筆配對紀錄](../../research/phase-3f/COMPONENT_INVENTORY.json) · [S07 場景色配對](../styles/S07-cinematic-impact/COLOR_PAIRING.md) · [共用 token 語意](../shared-tokens/SEMANTIC_CONTRACT.md)
