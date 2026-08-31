
import pandas as pd

# Load CSV
sales = pd.read_csv("sales.csv")
products = pd.read_csv("products.csv")

# Merge
df = sales.merge(products, on="product_id")

# Pivot: Category Sales
pivot = pd.pivot_table(
    df,
    values="quantity_sold",
    index="category",
    aggfunc="sum"
)

pivot.to_excel("Category_Sales_Report.xlsx")

print("Excel report created successfully!")
