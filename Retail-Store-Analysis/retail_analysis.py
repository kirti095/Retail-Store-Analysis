
import pandas as pd

# Load CSV files (you can export SQL tables to CSV or manually create CSV)
products = pd.read_csv("products.csv")
sales = pd.read_csv("sales.csv")
inventory = pd.read_csv("inventory.csv")

# Merge & Prepare Data
merged = sales.merge(products, on="product_id").merge(inventory, on="product_id")

# 1. Slow Moving Products
slow_moving = merged.groupby("product_name")["quantity_sold"].sum().sort_values()

print("\nSlow Moving Products:\n", slow_moving)

# 2. Category-wise Monthly Trend
sales['sale_date'] = pd.to_datetime(sales['sale_date'])
sales['month'] = sales['sale_date'].dt.month
monthly_trend = sales.merge(products, on="product_id") \
.groupby(["category", "month"])["quantity_sold"].sum()

print("\nSeasonal Monthly Trend:\n", monthly_trend)

# 3. Stock Turnover
inventory["avg_inventory"] = (inventory["opening_stock"] + inventory["closing_stock"]) / 2
turnover = sales.groupby("product_id")["quantity_sold"].sum().reset_index()
turnover = turnover.merge(inventory[["product_id", "avg_inventory"]], on="product_id")
turnover["stock_turnover_ratio"] = turnover["quantity_sold"] / turnover["avg_inventory"]

print("\nStock Turnover Ratio:\n", turnover)
