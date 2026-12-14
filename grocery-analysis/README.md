# 雜貨庫存與銷售分析

使用提供的 Kaggle 資料集，分析 990 筆紀錄、121 個商品名稱。

## 計算方式

- 商品庫存價值：每筆的 `Stock_Quantity × Unit_Price`，再依 `Product_Name` 加總。
- 最暢銷商品：依商品名稱加總 `Sales_Volume` 後，找出最高者。
- 九折收入：每筆的 `Sales_Volume × Unit_Price × 0.9`，再依商品名稱加總。假設所有銷售皆以資料中的單價成交並適用九折；這是估算收入，而非實際收款紀錄。
- 金額沿用原始資料的 `$` 符號，原始資料未明確指定貨幣。

## 結果

- 所有商品庫存價值合計：$332,654.71。
- 最暢銷商品：Bread Flour，銷售量合計 1,002。
- 九折後估算收入合計：$309,842.41。
- 每個商品的完整結果見 [product_results.csv](product_results.csv)。相同商品名稱的不同紀錄均合併計算。

## 執行

需要 Python 3，無須安裝額外套件。在此目錄執行：

```bash
python analyze.py
```

程式會讀取同目錄的原始 CSV，重新產生 `product_results.csv` 並印出摘要。

資料來源：[Grocery Inventory and Sales Dataset](https://www.kaggle.com/datasets/salahuddinahmedshuvo/grocery-inventory-and-sales-dataset)。

