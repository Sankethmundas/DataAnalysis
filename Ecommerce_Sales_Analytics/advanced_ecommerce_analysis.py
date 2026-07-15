import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import timedelta

print("Generating intermediate E-commerce dataset...")
np.random.seed(42)
dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='h')
data = {
    'OrderID': np.arange(1, len(dates) + 1),
    'CustomerID': np.random.randint(1000, 1500, size=len(dates)),
    'OrderDate': dates,
    'TotalAmount': np.random.uniform(15.0, 500.0, size=len(dates)),
    'Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Toys'], size=len(dates))
}
df = pd.DataFrame(data)

print("Performing RFM (Recency, Frequency, Monetary) Analysis...")
snapshot_date = df['OrderDate'].max() + timedelta(days=1)

rfm = df.groupby('CustomerID').agg({
    'OrderDate': lambda x: (snapshot_date - x.max()).days,
    'OrderID': 'count',
    'TotalAmount': 'sum'
}).rename(columns={'OrderDate': 'Recency', 'OrderID': 'Frequency', 'TotalAmount': 'MonetaryValue'})

r_labels = range(4, 0, -1)
f_labels = range(1, 5)
m_labels = range(1, 5)

r_quartiles = pd.qcut(rfm['Recency'], q=4, labels=r_labels)
f_quartiles = pd.qcut(rfm['Frequency'], q=4, labels=f_labels)
m_quartiles = pd.qcut(rfm['MonetaryValue'], q=4, labels=m_labels)

rfm = rfm.assign(R=r_quartiles.values, F=f_quartiles.values, M=m_quartiles.values)

def join_rfm(x): return str(x['R']) + str(x['F']) + str(x['M'])
rfm['RFM_Segment'] = rfm.apply(join_rfm, axis=1)

def rfm_level(df):
    if df['R'] == 4 and df['F'] == 4 and df['M'] == 4: return 'Champions'
    elif df['F'] == 4: return 'Loyal Customers'
    elif df['R'] == 4: return 'Recent Customers'
    elif df['R'] == 1 and df['F'] == 1: return 'Lost Customers'
    else: return 'Average'

rfm['Customer_Level'] = rfm.apply(rfm_level, axis=1)

print("\nRFM Customer Segmentation Complete:")
print(rfm['Customer_Level'].value_counts())

plt.figure(figsize=(10,6))
sns.scatterplot(x='Recency', y='MonetaryValue', hue='Customer_Level', data=rfm, palette='Set1')
plt.title('Customer Segments: Recency vs Monetary Value')
save_dir = 'Ecommerce_Sales_Analytics' if os.path.exists('Ecommerce_Sales_Analytics') else '.'

plt.savefig(os.path.join(save_dir, 'rfm_analysis.png'))
print(f"Saved RFM visualization as {os.path.join(save_dir, 'rfm_analysis.png')}")

rfm.to_csv(os.path.join(save_dir, 'customer_segments.csv'))
print(f"Saved data to {os.path.join(save_dir, 'customer_segments.csv')}")
