SELECT 
    Attrition,
    ROUND(AVG(Monthly_Income), 2) AS Avg_Monthly_Income,
    COUNT(Employee_ID) AS Total_Employees
FROM employee_records
GROUP BY Attrition;

SELECT 
    Job_Role,
    COUNT(Employee_ID) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
    ROUND((SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(Employee_ID)), 2) AS Attrition_Rate_Percentage
FROM employee_records
GROUP BY Job_Role
ORDER BY Attrition_Rate_Percentage DESC;

SELECT 
    Work_Life_Balance_Rating,
    COUNT(Employee_ID) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left
FROM employee_records
GROUP BY Work_Life_Balance_Rating
ORDER BY Work_Life_Balance_Rating;
