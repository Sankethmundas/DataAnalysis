SELECT 
    Category,
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
    COUNT(DISTINCT Order_ID) AS Number_Of_Orders
FROM sales
GROUP BY Category
ORDER BY Total_Revenue DESC;

SELECT 
    Order_Year,
    Order_Month,
    ROUND(SUM(Total_Amount), 2) AS Monthly_Revenue
FROM sales
GROUP BY Order_Year, Order_Month
ORDER BY Order_Year, Order_Month;

SELECT 
    Product_Name,
    SUM(Quantity) AS Total_Sold
FROM sales
GROUP BY Product_Name
ORDER BY Total_Sold DESC
LIMIT 5;

SELECT 
    CASE 
        WHEN Customer_Age < 25 THEN 'Under 25'
        WHEN Customer_Age BETWEEN 25 AND 35 THEN '25-35'
        WHEN Customer_Age BETWEEN 36 AND 50 THEN '36-50'
        ELSE 'Over 50'
    END AS Age_Group,
    ROUND(AVG(Total_Amount), 2) AS Average_Order_Value,
    COUNT(DISTINCT Customer_ID) AS Customer_Count
FROM sales
GROUP BY Age_Group
ORDER BY Average_Order_Value DESC;
