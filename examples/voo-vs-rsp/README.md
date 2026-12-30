# VOO vs RSP：PRISM S06 HTML 簡報

直接用瀏覽器開啟 [index.html](index.html)。頁面、圖表、資料表及兩套主題都由本機檔案提供。

- 使用「上一頁／下一頁」、頁碼或方向鍵切頁。Page Up／Page Down 也可切頁，Home／End 跳至首尾。
- 「淺色」可切換主題。窄視窗會重排，較長的投影片可向下捲動。
- 停用 JavaScript 時，六頁按順序展開，並保留可用的頁首目錄。
- 瀏覽器的列印／另存 PDF 會輸出全部六頁。Chrome 的 CSS 紙張尺寸為 13⅓ × 7½ 英寸，使用淺色主題。若列印對話框加入瀏覽器頁首頁尾，可在其中關閉。

## 資料

歷史績效使用截至 2025-12-31 的美元 NAV 年化總回報，含分派再投資，基金費後、投資者稅前。三個期間重疊，差值以 VOO 減 RSP 的百分點計算。RSP 的十年回報包括前身基金。費率使用投影片所標日期的披露。加權、集中度及輪動頁的模型都是示意，沒有混入實際持倉、AI 收入或預測回報。

- [Vanguard 2025 股東年報](https://www.sec.gov/Archives/edgar/data/36405/000110465926021519/R2.htm)
- [Vanguard VOO 招股章程](https://www.sec.gov/Archives/edgar/data/36405/000003640526000183/f44783d1.htm)
- [Invesco RSP 2025 年底資料表，由泰國 SEC 保存](https://market.sec.or.th/public/mrap/MRAPFile.aspx?FILESEQUENCE=1&FUNDCOMPRUNCODE=MF09652567&FUNDNAME=KKP_EWUS500-UH_FUND&PERIOD=2026-02-27&REPORTID=48#page=21)
- [S&P DJI 等權指數方法](https://www.spglobal.com/spdji/en/indices/equity/sp-500-equal-weight-index/)

## 本機驗收

`tokens.css` 是 CP07 S06 明暗語意與實際使用元件槽的靜態匯出。HTML 保存圖表、表格及限定文字，JavaScript 負責逐頁導覽和主題切換。沒有建置步驟。

Chrome 159 驗證了 1440×900、1280×720 的 16:9 投影片，以及 390px、320px 的窄版重排。六張本機畫面位於 Git 忽略的 `evidence/`。另驗證了點擊、鍵盤、可見焦點、減少動態、兩主題 30 個對比檢查、無 JavaScript 及六頁 960×540 pt PDF 輸出。頁面主控台錯誤為零。其他瀏覽器、觸控真機、讀屏及實體印表機尚待實測。
