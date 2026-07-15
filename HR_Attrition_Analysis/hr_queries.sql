-- ==========================================
-- ADVANCED HR EMPLOYEE ATTRITION SQL QUERIES
-- Demonstrating Window Functions, CTEs, and Business Insights
-- ==========================================

-- 1. Ranking Job Roles by Attrition Rate
-- Demonstrates: CTEs, Window Functions (DENSE_RANK)
WITH AttritionStats AS (
    SELECT 
        Job_Role,
        COUNT(Employee_ID) AS Total_Employees,
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
        ROUND(
            (SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(Employee_ID), 
            2
        ) AS Attrition_Rate
    FROM employee_records
    GROUP BY Job_Role
)
SELECT 
    Job_Role,
    Total_Employees,
    Employees_Left,
    Attrition_Rate,
    DENSE_RANK() OVER (ORDER BY Attrition_Rate DESC) AS Attrition_Rank
FROM AttritionStats
ORDER BY Attrition_Rate DESC;


-- 2. Identifying Employees Paid Below Department Average
-- Demonstrates: Window Functions (AVG OVER Partition) to find salary outliers
WITH DepartmentSalaries AS (
    SELECT 
        Employee_ID,
        Department,
        Job_Role,
        Monthly_Income,
        AVG(Monthly_Income) OVER(PARTITION BY Department) AS Avg_Dept_Income
    FROM employee_records
)
SELECT 
    Employee_ID,
    Department,
    Job_Role,
    Monthly_Income,
    ROUND(Avg_Dept_Income, 2) AS Avg_Dept_Income,
    ROUND(Monthly_Income - Avg_Dept_Income, 2) AS Salary_Difference
FROM DepartmentSalaries
WHERE Monthly_Income < Avg_Dept_Income
ORDER BY Department, Salary_Difference ASC;


-- 3. Attrition Correlation with Work-Life Balance and Satisfaction
-- Demonstrates: Aggregated pivot-like metrics
SELECT 
    Work_Life_Balance_Rating,
    COUNT(Employee_ID) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        (SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0) / COUNT(Employee_ID), 
        2
    ) AS Attrition_Percentage
FROM employee_records
GROUP BY Work_Life_Balance_Rating
ORDER BY Work_Life_Balance_Rating;

