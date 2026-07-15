-- ==========================================
-- ADVANCED E-COMMERCE SALES ANALYSIS QUERIES
-- Demonstrating CTEs, Window Functions, and Subqueries
-- ==========================================

-- 1. Monthly Revenue & Cumulative (Running) Revenue
-- Demonstrates: CTEs, Window Functions (SUM OVER)
WITH MonthlyRevenue AS (
    SELECT 
        Order_Year,
        Order_Month,
        ROUND(SUM(Total_Amount), 2) AS Monthly_Revenue
    FROM sales
    GROUP BY Order_Year, Order_Month
)
SELECT 
    Order_Year,
    Order_Month,
    Monthly_Revenue,
    ROUND(SUM(Monthly_Revenue) OVER (
        PARTITION BY Order_Year 
        ORDER BY Order_Month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ), 2) AS Cumulative_Yearly_Revenue
FROM MonthlyRevenue
ORDER BY Order_Year, Order_Month;


-- 2. Top 3 Selling Products Per Category
-- Demonstrates: CTEs, Window Functions (DENSE_RANK)
WITH RankedProducts AS (
    SELECT 
        Category,
        Product_Name,
        SUM(Quantity) AS Total_Quantity_Sold,
        DENSE_RANK() OVER (
            PARTITION BY Category 
            ORDER BY SUM(Quantity) DESC
        ) AS Product_Rank
    FROM sales
    GROUP BY Category, Product_Name
)
SELECT 
    Category,
    Product_Name,
    Total_Quantity_Sold,
    Product_Rank
FROM RankedProducts
WHERE Product_Rank <= 3
ORDER BY Category, Product_Rank;


-- 3. Customer Cohort & Demographic Analysis
-- Demonstrates: Conditional Aggregation and Subquery Metrics
WITH CustomerDemographics AS (
    SELECT 
        Customer_ID,
        Total_Amount,
        CASE 
            WHEN Customer_Age < 25 THEN 'Under 25'
            WHEN Customer_Age BETWEEN 25 AND 35 THEN '25-35'
            WHEN Customer_Age BETWEEN 36 AND 50 THEN '36-50'
            ELSE 'Over 50'
        END AS Age_Group
    FROM sales
)
SELECT 
    Age_Group,
    COUNT(DISTINCT Customer_ID) AS Total_Unique_Customers,
    ROUND(SUM(Total_Amount), 2) AS Total_Spend,
    ROUND(AVG(Total_Amount), 2) AS Average_Order_Value
FROM CustomerDemographics
GROUP BY Age_Group
ORDER BY Total_Spend DESC;

