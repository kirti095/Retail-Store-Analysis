
"""
automated_dashboard.py
Combined SQL + Python automated dashboard generator.

- Connects to MySQL (config.json) or falls back to CSVs
- Runs aggregation queries
- Generates Matplotlib charts (each chart saved as PNG)
- Writes Category_Sales_Report.xlsx
- Renders an HTML dashboard (dashboard.html) embedding charts + tables
- Opens the dashboard automatically

Usage:
    python automated_dashboard.py
"""

import os
import json
import sys
import traceback
import datetime
import webbrowser

import pandas as pd
import matplotlib.pyplot as plt
from jinja2 import Template

# Try importing mysql connector
try:
    import mysql.connector
except Exception:
    mysql = None


# -------------------------
# Helper functions
# -------------------------
def ensure_dirs(path):
    os.makedirs(path, exist_ok=True)


def load_config():
    cfg_path = "config.json"
    if not os.path.exists(cfg_path):
        raise FileNotFoundError("Missing config.json file.")
    with open(cfg_path, "r", encoding="utf-8") as f:
        return json.load(f)


def fetch_data_from_mysql(cfg):
    mysql_cfg = cfg["mysql"]
    conn = mysql.connector.connect(
        host=mysql_cfg.get("host", "localhost"),
        port=mysql_cfg.get("port", 3306),
        user=mysql_cfg.get("user"),
        password=mysql_cfg.get("password"),
        database=mysql_cfg.get("database")
    )
    products = pd.read_sql("SELECT * FROM products", conn)
    sales = pd.read_sql("SELECT * FROM sales", conn)
    inventory = pd.read_sql("SELECT * FROM inventory", conn)
    conn.close()
    return products, sales, inventory


def load_data_from_csv():
    products = pd.read_csv("products.csv")
    sales = pd.read_csv("sales.csv")
    inventory = pd.read_csv("inventory.csv")
    return products, sales, inventory


# -------------------------
# Analysis functions
# -------------------------
def compute_slow_moving(sales_df, products_df):
    merged = sales_df.merge(products_df, on="product_id", how="left")
    slow = merged.groupby("product_name")["quantity_sold"].sum().sort_values()
    return slow.reset_index().rename(columns={"quantity_sold": "total_sold"})


def compute_monthly_category_trend(sales_df, products_df):
    sales_df = sales_df.copy()
    sales_df["sale_date"] = pd.to_datetime(sales_df["sale_date"])
    sales_df["month"] = sales_df["sale_date"].dt.month
    merged = sales_df.merge(products_df, on="product_id", how="left")
    return merged.groupby(["category", "month"], as_index=False)["quantity_sold"].sum()


def compute_stock_turnover(sales_df, inventory_df, products_df):
    total_sales = sales_df.groupby("product_id", as_index=False)["quantity_sold"].sum()
    inventory_df["avg_inventory"] = (inventory_df["opening_stock"] + inventory_df["closing_stock"]) / 2
    df = total_sales.merge(inventory_df[["product_id", "avg_inventory"]], on="product_id")
    df["stock_turnover_ratio"] = df["quantity_sold"] / df["avg_inventory"]
    return df.merge(products_df[["product_id", "product_name"]], on="product_id")


# -------------------------
# Charting functions
# -------------------------
def save_bar_chart(series_or_df, out_path, title="", xlabel="", ylabel=""):
    plt.figure(figsize=(5, 3))   # medium size
    if isinstance(series_or_df, pd.Series):
        plt.bar(series_or_df.index.astype(str), series_or_df.values)
        plt.xticks(rotation=30, ha="right")
    elif isinstance(series_or_df, pd.DataFrame) and series_or_df.shape[1] == 2:
        plt.bar(series_or_df.iloc[:, 0].astype(str), series_or_df.iloc[:, 1].values)
        plt.xticks(rotation=30, ha="right")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_line_chart(df, x_col, y_col, out_path, title="", xlabel="", ylabel=""):
    plt.figure(figsize=(5, 3))
    plt.plot(df[x_col], df[y_col])
    plt.xticks(rotation=30, ha="right")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


# -------------------------
# HTML Template
# -------------------------
DASHBOARD_TEMPLATE = """
<!doctype html>
<html>
<head>
<meta charset="utf-8"/>
<title>Retail Store Dashboard</title>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<style>
    body{font-family: Arial; margin:0; padding:20px; background:#eef2f7;}
    .container{max-width:1200px; margin:auto;}
    header{display:flex; justify-content:space-between; align-items:center;}
    .cards{display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:18px; margin-top:20px;}
    .card{
        background:#fff; padding:14px; border-radius:10px;
        box-shadow:0 3px 8px rgba(0,0,0,0.08);
    }
    img{width:100%; border-radius:6px;}
    table{width:100%; border-collapse:collapse; background:white;}
    th,td{padding:8px 10px; border-bottom:1px solid #ddd;}
    th{background:#0077ff; color:white;}
    tr:nth-child(even){background:#f1f6ff;}
</style>
</head>
<body>
<div class="container">
<header>
    <h1>Retail Store Dashboard</h1>
    <div>{{ run_time }}</div>
</header>

<section class="cards">
    <div class="card"><h3>Category Sales</h3><img src="charts/category_sales.png"></div>
    <div class="card"><h3>Slow Moving Products</h3><img src="charts/slow_moving.png"></div>
    <div class="card"><h3>Stock Turnover</h3><img src="charts/stock_turnover.png"></div>
    <div class="card"><h3>Monthly Trend</h3><img src="charts/monthly_trend.png"></div>
</section>

<h2 style="margin-top:30px;">Detailed Tables</h2>

<div class="card">{{ slow_table | safe }}</div>
<div class="card" style="margin-top:20px;">{{ turnover_table | safe }}</div>

</div>
</body>
</html>
"""


# -------------------------
# MAIN PIPELINE
# -------------------------
def main():
    try:
        cfg = load_config()
    except Exception as e:
        print("Config error:", e)
        sys.exit(1)

    out_root = cfg.get("output_folder", "outputs")
    charts_folder = os.path.join(out_root, "charts")
    ensure_dirs(charts_folder)

    # ------------------------
    # LOAD DATA
    # ------------------------
    try:
        if cfg.get("use_mysql", True):
            products_df, sales_df, inventory_df = fetch_data_from_mysql(cfg)
            print("Loaded from MySQL.")
        else:
            raise Exception("use_mysql disabled.")
    except:
        print("MySQL failed → loading CSVs…")
        products_df, sales_df, inventory_df = load_data_from_csv()

    # ------------------------
    # ANALYSIS
    # ------------------------
    slow_moving_df = compute_slow_moving(sales_df, products_df)
    monthly_trend_df = compute_monthly_category_trend(sales_df, products_df)
    turnover_df = compute_stock_turnover(sales_df, inventory_df, products_df)

    # Excel output
    excel_path = os.path.join(out_root, "Category_Sales_Report.xlsx")
    cat_pivot = sales_df.merge(products_df).groupby("category", as_index=False)["quantity_sold"].sum()
    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        cat_pivot.to_excel(writer, "Category_Sales", index=False)
        slow_moving_df.to_excel(writer, "Slow_Moving", index=False)
        turnover_df.to_excel(writer, "Stock_Turnover", index=False)

    # ------------------------
    # CHARTS
    # ------------------------
    save_bar_chart(
        pd.Series(cat_pivot["quantity_sold"].values, index=cat_pivot["category"]),
        os.path.join(charts_folder, "category_sales.png"),
        "Category Sales", "Category", "Quantity"
    )

    save_bar_chart(
        pd.Series(slow_moving_df["total_sold"].values, index=slow_moving_df["product_name"]),
        os.path.join(charts_folder, "slow_moving.png"),
        "Slow Moving Products", "Product", "Total Sold"
    )

    save_bar_chart(
        turnover_df[["product_name", "stock_turnover_ratio"]],
        os.path.join(charts_folder, "stock_turnover.png"),
        "Stock Turnover Ratio", "Product", "Ratio"
    )

    monthly_pivot = monthly_trend_df.pivot(index="month", columns="category", values="quantity_sold").fillna(0)
    monthly_pivot["total"] = monthly_pivot.sum(axis=1)
    save_line_chart(
        monthly_pivot.reset_index(),
        "month", "total",
        os.path.join(charts_folder, "monthly_trend.png"),
        "Monthly Sales Trend", "Month", "Quantity"
    )

    # ------------------------
    # HTML OUTPUT
    # ------------------------
    slow_table_html = slow_moving_df.to_html(index=False, classes="table")
    turnover_table_html = turnover_df[
        ["product_name", "quantity_sold", "avg_inventory", "stock_turnover_ratio"]
    ].to_html(index=False, classes="table", float_format="%.2f")

    tpl = Template(DASHBOARD_TEMPLATE)
    rendered = tpl.render(
        run_time=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        slow_table=slow_table_html,
        turnover_table=turnover_table_html
    )

    dashboard_path = os.path.join(out_root, "dashboard.html")
    with open(dashboard_path, "w", encoding="utf-8") as f:
        f.write(rendered)

    print("Dashboard saved to:", dashboard_path)
    webbrowser.open("file://" + os.path.abspath(dashboard_path))


if __name__ == "__main__":
    main()
