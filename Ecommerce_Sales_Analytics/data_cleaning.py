import pandas as pd
import numpy as np

def clean_ecommerce_data(file_path):
    print("Loading data...")
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print("Data file not found. Please ensure 'raw_sales_data.csv' is in the folder.")
        return

    print("Initial Data Shape:", df.shape)
    
    df['Customer_Age'] = df['Customer_Age'].fillna(df['Customer_Age'].mean())
    df['Category'] = df['Category'].fillna('Unknown')
    
    df = df.dropna(subset=['Order_ID', 'Total_Amount'])

    df['Order_Date'] = pd.to_datetime(df['Order_Date'])

    df = df.drop_duplicates()

    df['Order_Year'] = df['Order_Date'].dt.year
    df['Order_Month'] = df['Order_Date'].dt.month

    print("\nBasic Statistics of Total Amount:")
    print(df['Total_Amount'].describe())

    cleaned_file_path = 'cleaned_sales_data.csv'
    df.to_csv(cleaned_file_path, index=False)
    print(f"\nData cleaning complete! Saved to {cleaned_file_path}")

if __name__ == "__main__":
    pass
