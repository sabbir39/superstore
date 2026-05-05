import pandas as pd

# Load the file
df = pd.read_csv('superstore.csv')

# View the first 5 rows
print(df.head())

# Check for missing values
print(df.isnull().sum())

# Basic statistics
print(df.describe())
# Total sales
print(df['Sales'].sum())
# Total profit 
print(df['Profit'].sum())
# Average sales per order
print(df['Sales'].mean())
# Average profit per order
print(df['Profit'].mean())
# Sales by category
print(df.groupby('Category')['Sales'].sum())
# Profit by category
print(df.groupby('Category')['Profit'].sum())
# Sales by region
print(df.groupby('Region')['Sales'].sum())
# Profit by region
print(df.groupby('Region')['Profit'].sum())
# Top 5 products by sales
print(df.groupby('Product.Name')['Sales'].sum().sort_values(ascending=False).head(5))
# Top 5 products by profit
print(df.groupby('Product.Name')['Profit'].sum().sort_values(ascending=False).head(5))
# Convert to datetime and set as index
df['Order.Date'] = pd.to_datetime(df['Order.Date'])
df = df.set_index('Order.Date')
# Sales by month
print(df.groupby(pd.Grouper(level='Order.Date', freq='ME'))['Sales'].sum())
# Profit by month
print(df.groupby(pd.Grouper(level='Order.Date', freq='ME'))['Profit'].sum())

# Correlation between sales and profit
print(df[['Sales', 'Profit']].corr())
