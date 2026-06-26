import pandas as pd
import numpy as np
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print("Generating intermediate HR dataset...")
np.random.seed(101)
n_employees = 1000
data = {
    'EmployeeID': np.arange(1, n_employees + 1),
    'Age': np.random.normal(35, 8, n_employees).astype(int),
    'MonthlyIncome': np.random.normal(6000, 2000, n_employees).astype(int),
    'JobSatisfaction': np.random.choice([1, 2, 3, 4], size=n_employees, p=[0.1, 0.2, 0.4, 0.3]),
    'YearsAtCompany': np.random.exponential(5, n_employees).astype(int),
}
df = pd.DataFrame(data)

prob_attrition = 1 / (1 + np.exp(-(-0.05*df['Age'] - 0.5*df['JobSatisfaction'] - 0.0001*df['MonthlyIncome'] + 4.5)))
df['Attrition'] = np.random.binomial(1, prob_attrition)

print("\nPerforming Statistical Hypothesis Testing...")
income_left = df[df['Attrition'] == 1]['MonthlyIncome']
income_stayed = df[df['Attrition'] == 0]['MonthlyIncome']

t_stat, p_value = stats.ttest_ind(income_stayed, income_left)
print(f"T-statistic: {t_stat:.2f}, P-value: {p_value:.4f}")
if p_value < 0.05:
    print("Conclusion: There is a statistically significant difference in salaries between employees who leave and stay.")
else:
    print("Conclusion: Salary difference is NOT statistically significant.")

print("\nTraining Logistic Regression Model to Predict Attrition...")
X = df[['Age', 'MonthlyIncome', 'JobSatisfaction', 'YearsAtCompany']]
y = df['Attrition']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
print(f"Model Accuracy: {accuracy * 100:.2f}%\n")
print("Detailed Classification Report:")
print(classification_report(y_test, predictions))

df.to_csv('hr_predictive_data.csv', index=False)
print("Saved data to hr_predictive_data.csv")
