# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

nan = np.nan
data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": pd.date_range("2026-11-01", periods=15, freq="2D").strftime("%Y-%m-%d"),
    "Region": ["North", "South", "East", "West", "North", nan, "East", "West",
               "South", "North", "East", "West", "South", "North", "East"],
    "Category": ["Electronics", "Grocery", "Clothing", "Electronics", "Grocery",
                 "Clothing", nan, "Grocery", "Electronics", "Clothing",
                 "Electronics", "Grocery", "Clothing", "Electronics", "Grocery"],
    "Product": ["Laptop", "Rice", "Jeans", "Phone", "Oil", "Shirt", "Tablet", "Sugar",
                "Camera", "Jacket", nan, "Flour", "Saree", "Monitor", "Tea"],
    "Units_Sold": [3, 50, 20, 8, 40, nan, 5, 60, 2, 15, 6, 45, 12, 4, nan],
    "Unit_Price": [55000, 60, 1200, 25000, 150, 800, nan, 45, 40000, 3000,
                   18000, 40, 2500, 15000, 250],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)  # 2 duplicate rows
df["Date"] = pd.to_datetime(df["Date"])

print("Raw shape:", df.shape)
print("Missing values:\n", df.isna().sum(), "\n")

df = df.drop_duplicates().reset_index(drop=True)
print("After removing duplicates:", df.shape)

for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category", "Product"]:
    df[col] = df[col].fillna(df[col].mode()[0])
print("Missing after imputation:", int(df.isna().sum().sum()), "\n")

# Series arithmetic with index alignment (on Order_ID)
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total = units * price
df["Total_Sales"] = df["Order_ID"].map(total)

print("loc  - North region orders:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]], "\n")
print("iloc - first 3 rows, first 4 columns:")
print(df.iloc[:3, :4], "\n")

print("Summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]), "\n")
print("Summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]), "\n")
print("describe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())
df.to_csv("cleaned_sales.csv", index=False)
