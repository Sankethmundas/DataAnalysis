import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def analyze_hr_data(file_path):
    print("Loading HR Data...")
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print("Data file not found. Please ensure 'hr_data.csv' is present.")
        return

    print("Data loaded successfully. Rows and Columns:", df.shape)

    df['Attrition_Binary'] = df['Attrition'].apply(lambda x: 1 if x == 'Yes' else 0)
    attrition_rate = df['Attrition_Binary'].mean() * 100
    print(f"Overall Company Attrition Rate: {attrition_rate:.2f}%")

    plt.figure(figsize=(10, 6))
    sns.countplot(x='Department', hue='Attrition', data=df, palette='Set2')
    plt.title('Employee Attrition by Department')
    plt.xlabel('Department')
    plt.ylabel('Number of Employees')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('attrition_by_dept.png')
    print("Saved plot: attrition_by_dept.png")

    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    
    plt.figure(figsize=(12, 8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Matrix of HR Variables')
    plt.tight_layout()
    plt.savefig('correlation_heatmap.png')
    print("Saved plot: correlation_heatmap.png")

if __name__ == "__main__":
    pass
