import pandas as pd
import numpy as np
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print("Generating intermediate HR dataset...")
np.random.seed(101)
n_employees = 1000

departments = np.random.choice(['Sales', 'R&D', 'HR'], size=n_employees, p=[0.3, 0.6, 0.1])
job_roles = []
for dept in departments:
    if dept == 'Sales':
        job_roles.append(np.random.choice(['Sales Executive', 'Sales Representative']))
    elif dept == 'R&D':
        job_roles.append(np.random.choice(['Research Scientist', 'Laboratory Technician', 'Developer']))
    else:
        job_roles.append(np.random.choice(['HR Partner', 'Recruiter']))

data = {
    'Employee_ID': np.arange(1, n_employees + 1),
    'EmployeeID': np.arange(1, n_employees + 1), # Compatibility alias
    'Age': np.random.normal(35, 8, n_employees).astype(int),
    'Monthly_Income': np.random.normal(6000, 2000, n_employees).astype(int),
    'MonthlyIncome': np.random.normal(6000, 2000, n_employees).astype(int), # Compatibility alias
    'Job_Satisfaction': np.random.choice([1, 2, 3, 4], size=n_employees, p=[0.1, 0.2, 0.4, 0.3]),
    'JobSatisfaction': np.random.choice([1, 2, 3, 4], size=n_employees, p=[0.1, 0.2, 0.4, 0.3]), # Compatibility alias
    'Years_At_Company': np.random.exponential(5, n_employees).astype(int),
    'YearsAtCompany': np.random.exponential(5, n_employees).astype(int), # Compatibility alias
    'Department': departments,
    'Job_Role': job_roles,
    'Work_Life_Balance_Rating': np.random.choice([1, 2, 3, 4], size=n_employees, p=[0.1, 0.2, 0.5, 0.2])
}
df = pd.DataFrame(data)

prob_attrition = 1 / (1 + np.exp(-(-0.05*df['Age'] - 0.5*df['JobSatisfaction'] - 0.0001*df['MonthlyIncome'] + 4.5)))
df['Attrition_Binary'] = np.random.binomial(1, prob_attrition)
df['Attrition'] = df['Attrition_Binary'].apply(lambda x: 'Yes' if x == 1 else 'No')

print("\nPerforming Statistical Hypothesis Testing...")
income_left = df[df['Attrition_Binary'] == 1]['MonthlyIncome']
income_stayed = df[df['Attrition_Binary'] == 0]['MonthlyIncome']

t_stat, p_value = stats.ttest_ind(income_stayed, income_left)
print(f"T-statistic: {t_stat:.2f}, P-value: {p_value:.4f}")
if p_value < 0.05:
    print("Conclusion: There is a statistically significant difference in salaries between employees who leave and stay.")
else:
    print("Conclusion: Salary difference is NOT statistically significant.")

from sklearn.preprocessing import StandardScaler

print("\nTraining Logistic Regression Model to Predict Attrition...")
X = df[['Age', 'MonthlyIncome', 'JobSatisfaction', 'YearsAtCompany']]
y = df['Attrition']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Feature Scaling - crucial for Logistic Regression regularized solvers
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Handling class imbalance with class_weight='balanced'
model = LogisticRegression(class_weight='balanced', random_state=42)
model.fit(X_train_scaled, y_train)

predictions = model.predict(X_test_scaled)

accuracy = accuracy_score(y_test, predictions)
print(f"Model Accuracy: {accuracy * 100:.2f}%\n")
print("Detailed Classification Report (with Scaled Features & Balanced Class Weights):")
print(classification_report(y_test, predictions))

df.to_csv('hr_predictive_data.csv', index=False)
print("Saved data to hr_predictive_data.csv")
