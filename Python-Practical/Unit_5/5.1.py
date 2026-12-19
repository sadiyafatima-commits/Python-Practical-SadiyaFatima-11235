# end to end sales data cleaning & aggregation
import pandas as pd
import numpy as np

# Create DataFrame
data = {
    'Order_ID': [101,102,103,104,105,106,107,108,109,110,
                 111,112,113,114,115,101,102],
    'Date': ['2026-01-01','2026-01-02','2026-01-03',
             '2026-01-04','2026-01-05','2026-01-06',
             '2026-01-07','2026-01-08','2026-01-09',
             '2026-01-10','2026-01-11','2026-01-12',
             '2026-01-13','2026-01-14','2026-01-15',
             '2026-01-01','2026-01-02'],
    'Region': ['North','South','East','West','North',
               'South','East','West','North','South',
               'East','West','North','South','East',
               'North','South'],
    'Category': ['Electronics','Clothing','Food','Electronics',
                 'Food','Clothing','Electronics','Food',
                 'Clothing','Electronics','Food','Clothing',
                 'Electronics','Food','Clothing',
                 'Electronics','Clothing'],
    'Product': ['Mobile','Shirt','Rice','Laptop','Wheat',
                'Jeans','TV','Sugar','Shoes','Phone',
                'Milk','Jacket','Tablet','Oil','Watch',
                'Mobile','Shirt'],
    'Units_Sold': [2,3,5,1,4,np.nan,2,6,3,2,
                   5,4,1,3,2,2,3],
    'Unit_Price': [10000,500,100,50000,200,np.nan,
                   15000,80,1000,12000,60,2000,
                   25000,150,3000,10000,500]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Convert date into datetime
df['Date'] = pd.to_datetime(df['Date'])

# Fill missing values using median
df['Units_Sold'] = df['Units_Sold'].fillna(
    df['Units_Sold'].median()
)

df['Unit_Price'] = df['Unit_Price'].fillna(
    df['Unit_Price'].median()
)

# Fill missing categorical values using mode
df['Region'] = df['Region'].fillna(
    df['Region'].mode()[0]
)

df['Category'] = df['Category'].fillna(
    df['Category'].mode()[0]
)

df['Product'] = df['Product'].fillna(
    df['Product'].mode()[0]
)

# Calculate total sales using Series arithmetic
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']

print("\nCleaned Data:")
print(df)

# DataFrame indexing using loc
print("\nUsing loc:")
print(df.loc[0:4, ['Product', 'Total_Sales']])

# DataFrame indexing using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Group by Region
print("\nRegion Wise Summary:")
print(df.groupby('Region')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Group by Category
print("\nCategory Wise Summary:")
print(df.groupby('Category')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Describe function
print("\nStatistical Description:")
print(df.describe())

# Data alignment using Series
s1 = df['Units_Sold']
s2 = df['Unit_Price']

print("\nSeries Alignment:")
print(s1 * s2)

print("\nFinal Sales Report Completed!")