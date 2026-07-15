# HR Employee Attrition & Satisfaction Analysis

## Overview
This project involves analyzing Human Resources data to identify the key drivers of employee turnover (attrition). The project uses statistical hypothesis testing and machine learning to understand the relationship between employee satisfaction, compensation, tenure, and their likelihood to leave the company.

---

## Detailed Project Walkthrough & Methodology

### 1. Exploratory Data Analysis (EDA) (`eda_and_stats.py`)
- **Attrition Distribution**: Computed overall company-wide attrition metrics and visualised how turnover rates scale across different corporate departments.
- **Correlation Heatmap**: Filtered numeric columns to build a correlation heatmap, discovering factors directly correlated with attrition (e.g., lower Job Satisfaction and lower Monthly Income).

### 2. Statistical Hypothesis Testing (`hr_advanced_analysis.py`)
- **Research Question**: Does monthly salary significantly differ between employees who stay and those who leave?
- **Method**: Conducted a two-sample Independent T-Test using `scipy.stats.ttest_ind`.
- **Results**: Extracted the T-statistic and $p$-value. Found that the salary difference is statistically significant ($p$-value < 0.05), which rejects the null hypothesis and confirms salary is a critical driver in attrition.

### 3. Machine Learning Classification (`hr_advanced_analysis.py`)
- **Features Used**: `Age`, `MonthlyIncome` (salary), `JobSatisfaction`, and `YearsAtCompany`.
- **Pipeline Scaling**: Used `StandardScaler` to normalize features. Scaling is critical since feature ranges differ drastically (e.g., Job Satisfaction from 1-4 vs. Monthly Income in thousands).
- **Addressing Class Imbalance**: Incorporated class weight balancing (`class_weight='balanced'`) in `LogisticRegression` to prevent classification bias toward the majority class (retained employees).
- **Evaluation**: Split data using train/test partitions (80/20) and reported performance metrics (Accuracy, Precision, Recall, and F1-Score).

### 4. Advanced SQL Queries (`hr_queries.sql`)
Developed optimized SQL queries to query internal databases:
- **CTEs and DENSE_RANK()**: Categorized job roles and ranked them based on their exact attrition rates to help HR focus retention campaigns on high-turnover roles.
- **Window Functions for Group Comparisons**: Implemented `AVG(Monthly_Income) OVER(PARTITION BY Department)` to identify individual employees who are paid below their department's average baseline.

---

## Visualizing Results

### Attrition Rates Across Departments
The following plot details the turnover (Yes vs. No) across HR, R&D, and Sales departments:

![Attrition by Department](./attrition_by_dept.png)

### Correlation Heatmap of HR Metrics
The heatmap below shows how variables like age, tenure, satisfaction, and income correlate:

![Correlation Heatmap](./correlation_heatmap.png)

---

## Technologies Used
- **Python**: Pandas, NumPy
- **Statistical Analysis**: SciPy (Independent T-Tests)
- **Machine Learning**: Scikit-Learn (Logistic Regression, StandardScaler, Classification Metrics)
- **Data Visualization**: Matplotlib, Seaborn
- **SQL**: Common Table Expressions (CTEs), Window Functions (`DENSE_RANK()`, `AVG() OVER (PARTITION BY...)`)

## Project Structure
- `eda_and_stats.py`: Script for generating visualizations and correlation heatmaps.
- `hr_advanced_analysis.py`: Script for hypothesis testing (T-tests) and training the predictive Logistic Regression model (with scaling and balance).
- `hr_queries.sql`: SQL scripts for calculating departmental attrition metrics.
- `hr_predictive_data.csv`: Output dataset with predictions and attrition flags.
- `attrition_by_dept.png`: Department-wise attrition count plot.
- `correlation_heatmap.png`: Correlation matrix plot of numerical features.


