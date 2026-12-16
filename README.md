# 地質工具箱

給邊坡監測、地質調查用的免費網頁小工具，打開網址就能用，不用安裝。

**👉 網址：https://common77.github.io/geo-tool/**

| 工具 | 網址 | 可以做什麼 |
|---|---|---|
| 地質剖面與柱狀圖 | [section-column.html](https://common77.github.io/geo-tool/section-column.html) | 匯入 DEM 和鑽孔地層表，畫地質剖面底圖和各孔柱狀圖，輸出 PNG／SVG |
| 地質圖與位態分析 | [geo-map.html](https://common77.github.io/geo-tool/geo-map.html) | 地質圖判讀與層面／節理位態分析 |
| 大地計算工具 | [geo-calc.html](https://common77.github.io/geo-tool/geo-calc.html) | 淺基礎承載力、上舉及砂湧、液化、樁基、建物抗浮、工址地盤分類等計算 |

- 輸入的資料只存在你自己的瀏覽器裡，不會上傳。
- 計算結果僅供參考，正式設計請依現行規範並由專業技師核對。
- 問題或建議歡迎來信：geology09023@gmail.com
- 以 [GNU GPL-3.0](LICENSE) 授權開放使用：可以自由使用、修改、分享，但改過的版本再公開時也要用同樣授權並公開原始碼。

---

### 給維護者：怎麼更新網頁

這個資料夾裡的檔案就是網站本身，改了檔案約 1 分鐘後網址就會是新版（瀏覽器按 Ctrl+F5 重新整理）。

1. 從電腦 `AI桌面\00其他東西\` 拿最新版工具，改成英文檔名（首頁是 `地質剖面\GeoKit首頁_index.html` → `index.html`；說明書 PDF 放 `manual/`）：
   - `地質剖面\地質剖面與柱狀圖.html` → `section-column.html`
   - `地質圖位態\地質圖與位態分析.html` → `geo-map.html`
   - `承載力砂湧計算\大地計算工具.html` → `geo-calc.html`
2. 執行下面指令，補上回主頁、意見回饋、人數統計和頁尾（電腦上的原始檔沒有這些）：
   ```
   python tools_add_feedback.py section-column.html 地質剖面與柱狀圖
   python tools_add_feedback.py geo-map.html 地質圖與位態分析
   python tools_add_feedback.py geo-calc.html 大地計算工具
   ```
3. 上傳覆蓋舊檔。

人數統計用 [GoatCounter](https://geotools-tw.goatcounter.com)，只記錄次數，不蒐集個人資料。
