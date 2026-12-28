# 動態與減少動態

**PROPOSED**：主題內的狀態反饋 120 ms，容器切換 200 ms，入場 280 ms，可用 ease-out。數值是設計起點。宣告 CSS duration 與實際事件的 elapsedTime、performance 時鐘及 Web Animations progress 分開判讀。等待頁面資料不是動畫時間。

動態順序為操作反饋、必要狀態切換、有限的節奏引導。出口應停在新狀態，移除閃爍及永續光效。捲動強調只作增強，不可要求精確速度。prefers-reduced-motion 下保留同一資訊終態，以零位移或即時替代，進度另以文字說明。模擬該媒體條件只證明瀏覽器狀態，不能代表原站全流程支援。
