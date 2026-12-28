# 量測與設計擷取

MEASURED 表示目標元素的 computed CSS 和 bounding box，保留選擇器與 CSS px。背景值可能透明。圖框尺寸只指該元素；未讀完整樣式表。DOCUMENTED 為第一方可讀文字。VISUALLY_ESTIMATED 只描述畫面關係。NOT_AVAILABLE 表示未取得。樣本非完整頁面盤點。

## IE01-C01

**OBSERVED**：IE01-C01 保存標題、導語、署名及訂閱提示前可讀的襯線正文片段。IE01-C01-SCROLL 顯示捲動後的片段和訂閱提示。**UNVERIFIED**：完整文章、編號註腳、註腳跳轉與回返、章節導航。CSS 類名命中一個 SECTION，只能證明候選元素存在。

| 證據 | 主標字級／行高／目標寬 | 段落候選取樣 | 圖說取樣 |
|---|---|---|---|
| IE01-C01-D | 32px／38px，寬 1440.0px | 15px／20px，寬 66.3px | NOT_AVAILABLE |
| IE01-C01-T | 27.2883px／32.4048px，寬 1024.0px | 13.6538px／18.205px，寬 60.4px | NOT_AVAILABLE |
| IE01-C01-M | 25px／29.6875px，寬 390.0px | 13px／17.3333px，寬 57.5px | NOT_AVAILABLE |

其餘導航、文章框、圖、表、段落、註腳、引文與摘要候選值依 [量測索引](EVIDENCE_INDEX.md) 查回。窄版比較各取樣的實際框寬；取樣缺席不代表網站全面欠缺該元件。

## IE01-C02

訪談在開場區顯示標題、署名和影像，正文與影像形成可比較的兩個閱讀區。可見段序支持版面類比。

| 證據 | 主標字級／行高／目標寬 | 段落候選取樣 | 圖說取樣 |
|---|---|---|---|
| IE01-C02-D | 32px／38px，寬 1372.0px | 20px／30px，寬 676.0px | NOT_AVAILABLE |
| IE01-C02-T | 27.2883px／32.4048px，寬 956.0px | 17.3076px／25.9613px，寬 468.0px | NOT_AVAILABLE |
| IE01-C02-M | 25px／29.6875px，寬 358.0px | 16px／24px，寬 358.0px | NOT_AVAILABLE |

其餘導航、文章框、圖、表、段落、註腳、引文與摘要候選值依 [量測索引](EVIDENCE_INDEX.md) 查回。窄版比較各取樣的實際框寬；取樣缺席不代表網站全面欠缺該元件。

## IE01-C03

公開文字有訪談開場、議題與攝影署名。Chrome 出現驗證頁，只有書目與公開文字證據；未用圖片補推字級或欄寬。

原站 CSS、bounding boxes、版面與控制狀態為 NOT_AVAILABLE。

IE01-C01 的 66.3／60.4／57.5px 來自短小的 `article p` 候選元素。**INFERRED**：IE01-C02 的實際正文段落樣本（676／468／358 CSS px，桌面／平板／手機）較適合比對閱讀欄；PRISM 的 66ch／38ic 為 **PROPOSED**。
