# 地質工具箱

邊坡監測與地質調查用的單檔網頁工具，透過 GitHub Pages 發布：
https://common77.github.io/geo-tool/

| 網頁 | 工具 | 電腦上的原始檔 |
|---|---|---|
| `section-column.html` | 地質剖面與柱狀圖 | `000其他東西\地質剖面\地質剖面與柱狀圖.html` |
| `geo-calc.html` | 大地工程計算工具 | `000其他東西\承載力砂湧計算\大地計算工具.html` |

## 怎麼更新

1. 在 GitHub 網頁打開這個 repo，點要更新的檔案（例如 `geo-calc.html`）。
2. 或直接按 **Add file → Upload files**，把電腦上的新版拖進來，**先把檔名改成上表的英文檔名**再上傳，就會覆蓋舊版。
3. 按 **Commit changes**，約 1 分鐘後網址就會是新版（瀏覽器可按 Ctrl+F5 強制重新整理）。

輸入的資料只存在使用者自己的瀏覽器，不會上傳。計算結果僅供參考。

## 意見回饋按鈕

工具頁左下角有「⌂ 回主頁」按鈕；每頁右下角有「✉ 意見回饋」按鈕（跳出小視窗：Gmail／預設郵件程式／複製信箱），並以 GoatCounter（geotools-tw.goatcounter.com）計數：首頁大徽章、工具頁右下小字顯示今日人數（台灣日期）與累計人數。換上新版檔案後，用下列指令重新加上：

```
python tools_add_feedback.py geo-calc.html 大地計算工具
python tools_add_feedback.py section-column.html 地質剖面與柱狀圖
```
