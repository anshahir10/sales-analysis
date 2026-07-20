import pandas as pd

df = pd.read_csv("../data/cleaned_superstore.csv")

print("========== DATA ANALYSIS ==========\n")

print("Total Sales:")
print(df["Sales"].sum())

print("\nTotal Profit:")
print(df["Profit"].sum())

print("\nAverage Sales:")
print(df["Sales"].mean())

print("\nAverage Profit:")
print(df["Profit"].mean())

print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum())

print("\nProfit by Category:")
print(df.groupby("Category")["Profit"].sum())

print("\nSales by Region:")
print(df.groupby("Region")["Sales"].sum())

print("\nProfit by Region:")
print(df.groupby("Region")["Profit"].sum())

print("\nTop 10 States by Sales:")
print(df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10))

print("\nTop 10 Cities by Sales:")
print(df.groupby("City")["Sales"].sum().sort_values(ascending=False).head(10))