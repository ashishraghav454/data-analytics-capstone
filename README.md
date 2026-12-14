# Online Retail Sales Analysis

## Project Overview
End-to-end data analytics project on a UK-based online retailer (1 Dec 2010 to 9 Dec 2011), using Python for cleaning and EDA and Power BI for an interactive dashboard.

## Problem Statement
The business needs to know when, where and what it sells the most, so that it can plan stock and marketing.

## Dataset Description
[UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail): 541,909 rows and 8 columns (InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country).

## Tools Used
Python (pandas, matplotlib, openpyxl), Power BI Desktop, Git and GitHub.

## Data Cleaning Process
- Removed 5,268 duplicate rows.
- Removed cancelled invoices, zero or negative quantity and price, and non-product codes (postage, fees).
- Removed two very large orders (80,995 and 74,215 units) that were later cancelled.
- Filled missing descriptions with "Unknown" and missing CustomerID with "Guest".
- Added Revenue, Month, Weekday and Hour columns. Final data: 522,502 rows.

## EDA
- Typical line item: median quantity 4, median unit price £2.08, median revenue £9.90.
- Quantity, UnitPrice and Revenue are strongly right-skewed. IQR outliers are mostly large orders and were kept.
- Quantity has the strongest linear relationship with Revenue.
- Full output is in `eda_summary.txt`.

## Visualizations
![Monthly revenue](charts/1_monthly_revenue.png)
![Top products](charts/2_top_products.png)
![Top countries](charts/3_top_countries.png)
![Weekday revenue](charts/4_weekday_revenue.png)
![Hourly revenue](charts/5_hourly_revenue.png)
![Correlation](charts/6_correlation.png)

## Power BI Dashboard
File: `retail_dashboard.pbix`. KPI cards (Revenue, Orders, Average Order Value), four charts, and Country and Date slicers.

![Dashboard](dashboard.png)

## Key Insights
1. Total revenue is about £10.0 million from 19,771 orders (average order value £505.85).
2. The UK contributes about 85% of revenue.
3. November 2011 was the best month (£1.45M), about 2.2 times the Jan to Aug average.
4. The Netherlands (£284K) and EIRE (£271K) are the largest markets outside the UK.
5. Thursday and Tuesday are the strongest days; Sunday is the weakest and no Saturday sales are recorded.
6. About 75% of revenue comes from orders placed between 10:00 and 15:59.

## Business Recommendations
1. Build up stock of popular products before September, ahead of the Sep to Nov peak.
2. Reduce dependence on the UK with targeted marketing in the Netherlands, EIRE, Germany and France.

## Conclusion
Sales are concentrated in the UK and peak before the holiday season. Better seasonal stock planning and international marketing are the main opportunities.

## How to Run
```
pip install pandas openpyxl matplotlib
python analysis.py
```
`cleaned_retail.csv` is created by the script and is not stored in the repository.
