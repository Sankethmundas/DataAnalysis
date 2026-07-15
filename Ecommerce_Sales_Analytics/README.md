# E-Commerce Sales Performance Analytics

## Overview
This project analyzes a comprehensive e-commerce dataset to uncover actionable business insights regarding sales trends, product profitability, and customer behavior. The analysis spans data cleaning, exploratory data analysis (EDA), and advanced customer segmentation using RFM (Recency, Frequency, Monetary) analysis.

---

## Detailed Project Walkthrough & Methodology

### 1. Data Pipeline & Cleaning (`data_cleaning.py`)
Real-world data is often incomplete or inconsistent. The data pipeline performs the following preprocessing steps:
- **Missing Value Imputation**: Imputed numerical features (e.g., `Customer_Age`) using column averages, and categorized missing categorical fields (e.g., `Category`) as `"Unknown"`.
- **Row Filtration**: Dropped records missing key transaction identifiers like `Order_ID` and `Total_Amount`.
- **Data Standardization**: Standardized order dates to datetime objects using Pandas (`to_datetime`), enabling time-series slicing.
- **De-duplication**: Identified and purged duplicate transaction records to maintain database integrity.
- **Feature Engineering**: Extracted temporal features (`Order_Year`, `Order_Month`) to facilitate seasonality and growth analysis.

### 2. Advanced SQL Analysis (`analysis_queries.sql`)
To enable high-performance data querying on transactional databases, we developed optimized SQL queries showcasing:
- **Common Table Expressions (CTEs)**: Restructured nested subqueries into readable, maintainable blocks.
- **Window Functions for Cumulative Metrics**: Implemented `SUM(Total_Amount) OVER (PARTITION BY Order_Year ORDER BY Order_Month)` to calculate running totals and track year-to-date revenue progress.
- **Category-Wise Rankings**: Implemented `DENSE_RANK() OVER (PARTITION BY Category ORDER BY SUM(Quantity) DESC)` to isolate and track the top 3 selling products inside each department.
- **Cohort Grouping**: Grouped customers into age bins (`Under 25`, `25-35`, `36-50`, `Over 50`) using conditional statements, analyzing Average Order Value (AOV) across segments.

### 3. RFM Customer Segmentation (`advanced_ecommerce_analysis.py`)
Using Recency, Frequency, and Monetary parameters, customers are segmented into target groups:
- **Recency (R)**: Days since the customer's last purchase.
- **Frequency (F)**: Total number of orders placed.
- **Monetary (M)**: Total transaction revenue contributed.
- **Scoring**: Built quartiles (`qcut`) to rate R, F, and M on a 1-to-4 scale. R scores are reversed (since low recency is better). R, F, and M scores are concatenated into an `RFM_Segment` (e.g., `444` for top customers).

---

## Visualizing Results

The RFM segmentation separates customer levels clearly based on Recency and Monetary Value:

![RFM Customer Segmentation Plot](./rfm_analysis.png)

---

## RFM Segment Business Strategies & Action Plans

Based on the customer segments generated in `customer_segments.csv`, the following targeted actions should be executed:
- **Champions** (Score 444): 
  - *Behavior*: Bought recently, buy frequently, and spend the most.
  - *Strategy*: Reward them. Offer early access to new products, loyalty programs, and personalized outreach. Avoid price-reduction discounts (they already buy).
- **Loyal Customers** (High Frequency):
  - *Behavior*: Buy regularly and spend well.
  - *Strategy*: Upsell higher-value products or subscription packages. Ask for reviews and testimonials.
- **Recent Customers** (High Recency):
  - *Behavior*: Bought recently, but not frequently.
  - *Strategy*: Send welcoming emails, onboarding guides, or small discount offers for their second purchase.
- **Lost Customers** (Low Recency & Frequency):
  - *Behavior*: Last purchase was a long time ago, with low frequency and spend.
  - *Strategy*: Low-cost re-engagement email campaigns. Ask for feedback to understand why they left.

---

## Technologies Used
- **Python**: Pandas, NumPy
- **Data Visualization**: Matplotlib, Seaborn
- **SQL**: Common Table Expressions (CTEs), Window Functions (`SUM() OVER()`, `DENSE_RANK()`)

## Project Structure
- `data_cleaning.py`: Script for preprocessing the raw sales data.
- `analysis_queries.sql`: SQL scripts for extracting core business metrics.
- `advanced_ecommerce_analysis.py`: Advanced Python script executing the RFM customer segmentation model and generating visualizations.
- `rfm_analysis.png`: Visualization output of the RFM segmentation.
- `customer_segments.csv`: Exported customer segments with R, F, and M scores.


