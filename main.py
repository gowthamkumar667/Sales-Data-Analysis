
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("output", exist_ok=True)

df = pd.read_csv("output/cleaned_sales_data.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

product_sales = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(5)

city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(12, 6))
plt.plot(monthly_sales.index.astype(str), monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("output/monthly_sales.png", dpi=300)
plt.close()

plt.figure(figsize=(9, 5))
plt.bar(category_sales.index, category_sales.values)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("output/category_sales.png", dpi=300)
plt.close()

plt.figure(figsize=(10, 6))
plt.barh(product_sales.index, product_sales.values)
plt.title("Top 5 Selling Products")
plt.xlabel("Total Sales")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("output/top_products.png", dpi=300)
plt.close()

plt.figure(figsize=(10, 6))
plt.barh(city_sales.index, city_sales.values)
plt.title("Top 5 Cities by Sales")
plt.xlabel("Total Sales")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("output/city_sales.png", dpi=300)
plt.close()

print("\n--- CHART GENERATION COMPLETED ---")
print("1. Monthly Sales Trend")
print("2. Sales by Category")
print("3. Top 5 Selling Products")
print("4. Top 5 Cities by Sales")
print("\nAll 4 charts saved successfully in output folder!")
