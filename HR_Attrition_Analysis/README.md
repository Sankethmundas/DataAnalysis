# HR Employee Attrition & Satisfaction Analysis

## Overview
This project involves analyzing Human Resources data to identify the key drivers of employee turnover (attrition). The project uses statistical hypothesis testing and machine learning to understand the relationship between employee satisfaction, compensation, tenure, and their likelihood to leave the company.

## Key Features
- **Exploratory Data Analysis (EDA)**: Analyzed attrition rates across different departments and generated correlation matrices to visualize relationships between numerical HR variables using Pandas and Seaborn.
- **Statistical Hypothesis Testing**: Conducted independent T-tests using SciPy to determine if the difference in average salaries between employees who left and those who stayed is statistically significant.
- **Predictive Modeling**: Built and evaluated a Logistic Regression machine learning model using Scikit-Learn to predict the probability of employee attrition based on features like age, income, job satisfaction, and tenure.
- **SQL Analytics**: Developed SQL queries to slice and dice employee demographics and calculate exact attrition percentages per job role and work-life balance ratings.

## Technologies Used
- **Python**: Pandas, NumPy
- **Statistical Analysis**: SciPy
- **Machine Learning**: Scikit-Learn (Logistic Regression)
- **Data Visualization**: Matplotlib, Seaborn
- **SQL**: Aggregation and reporting

## Project Structure
- `eda_and_stats.py`: Script for generating visualizations and correlation heatmaps.
- `hr_advanced_analysis.py`: Script for hypothesis testing (T-tests) and training the predictive Logistic Regression model.
- `hr_queries.sql`: SQL scripts for calculating departmental attrition metrics.
