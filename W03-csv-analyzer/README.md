# W03｜成績統計分析

## 1. 作品簡介與執行結果
- **本週目標**：讀取students.csv，計算每位學生的國英數三科平均
- **執行畫面 / 圖表 / 網頁連結**：
<img width="692" height="499" alt="image" src="https://github.com/user-attachments/assets/ef2bae85-17d9-4d3e-890d-6fbb8cf28964" />
## 2. 本週核心觀察與 Challenge
- **我的數據觀察 / 測試結果**：
  - csv.DictReader讀取資料後，可直接用欄位名稱存取成績
- **Challenge 挑戰紀錄**：
- 
  - [x] 本週專注完成基礎功能
  - [ ] 已完成進階挑戰：（簡述你改了什麼）

## 3. 遇到的問題與解決方式
- **卡關點**：從 CSV 讀進來的分數是字串，無法直接相加
- **怎麼解決的**：用int將分數轉成整數

## 4. 本週反思（Reflection）
1. students.csv讀取資料
2. 變成對應好的資料清單，可直接用欄位名稱抓出成績
