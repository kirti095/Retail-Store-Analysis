# 🛒 Retail Store Data Analysis | SQL + Python | Automated Dashboard

An end-to-end **Retail Analytics System** built using **MySQL, Python, Pandas, NumPy, Matplotlib, OpenPyXL, HTML, and CSS** to analyze retail sales, inventory, product performance, and business trends.

The project automates the complete analytics workflow — from **SQL data extraction and Python-based analysis to automated Excel reports, visualizations, and an interactive web dashboard**.

---

## 📌 Project Overview

Retail businesses generate large amounts of sales and inventory data that can be difficult to analyze manually.

This project was developed to create a **reusable and automated retail analytics workflow** that helps identify:

* 📊 Best-performing product categories
* 📦 Slow-moving products
* 📈 Monthly sales trends
* 🔄 Stock turnover performance
* 🏪 Inventory-related insights
* 💰 Category-wise sales performance

The complete workflow can be executed with a **single command**, automatically generating analysis outputs, charts, reports, and dashboard data.

---

## ⭐ Key Features

### 🗄️ 1. Retail SQL Database

Designed a structured relational database containing:

* **Products**
* **Sales**
* **Inventory**

Used MySQL to efficiently store, query, and analyze retail data.

### 🔍 2. SQL-Based Business Analysis

Developed optimized SQL queries to extract important business insights, including:

* Category-wise sales performance
* Monthly sales trends
* Slow-moving products
* Inventory levels
* Stock turnover
* Product performance

### 🐍 3. Python Data Analysis

Used Python to perform data processing and analysis with:

* **Pandas** for data manipulation
* **NumPy** for numerical analysis
* Data cleaning and transformation
* Automated analytical calculations

### 📊 4. Data Visualization

Created professional business visualizations using **Matplotlib**, including:

* Category Sales Analysis
* Monthly Sales Trends
* Stock Turnover Analysis
* Slow-Moving Products

These visualizations make complex retail data easier to understand and interpret.

### 📑 5. Automated Excel Reporting

Used **OpenPyXL** to automatically generate Excel reports containing analyzed retail data and key insights.

This eliminates repetitive manual reporting and makes the workflow reusable.

### 🌐 6. Interactive Web Dashboard

Built a responsive custom dashboard using:

* HTML
* CSS
* Jinja2 templating

The dashboard includes:

* KPI cards
* Data tables
* Business charts
* Retail performance insights
* Custom UI design

---

## 🔄 Project Workflow

```text
        Retail Data
             │
             ▼
      MySQL Database
             │
             ▼
       SQL Analysis
             │
             ▼
     Python Processing
       ┌─────┴─────┐
       ▼           ▼
   Pandas/NumPy   SQL Insights
       │
       ▼
   Data Analysis
       │
   ┌───┼───────────────┐
   ▼   ▼               ▼
Charts Excel Report  Dashboard
   │      │             │
   └──────┴─────────────┘
             │
             ▼
      Business Insights
```

---

## 🛠️ Technologies Used

| Technology     | Purpose                        |
| -------------- | ------------------------------ |
| **MySQL**      | Database design & SQL analysis |
| **Python**     | Data processing & automation   |
| **Pandas**     | Data cleaning & analysis       |
| **NumPy**      | Numerical computations         |
| **Matplotlib** | Data visualization             |
| **OpenPyXL**   | Automated Excel reporting      |
| **HTML**       | Dashboard structure            |
| **CSS**        | Dashboard styling              |
| **Jinja2**     | Dynamic dashboard templating   |
| **VS Code**    | Development environment        |

---

## 📊 Key Business Insights

The project focuses on generating actionable insights that can support retail decision-making.

### 📦 Inventory Optimization

Identifies **slow-moving products** that may require promotional strategies, inventory reduction, or improved purchasing decisions.

### 🏷️ Category Performance

Analyzes category-wise sales to identify strong and weak-performing product segments.

### 📈 Sales Trends

Analyzes monthly sales patterns to understand changes in retail performance and support future planning.

### 🔄 Stock Turnover

Evaluates inventory movement to help understand how efficiently products are being sold and replenished.

---

## 📁 Suggested Project Structure

```text
Retail-Store-Data-Analysis/
│
├── data/
│   └── retail_data.csv
│
├── database/
│   └── retail_database.sql
│
├── python/
│   ├── data_analysis.py
│   ├── data_cleaning.py
│   └── report_generator.py
│
├── queries/
│   └── analysis_queries.sql
│
├── reports/
│   └── retail_analysis.xlsx
│
├── charts/
│   ├── category_sales.png
│   ├── monthly_trends.png
│   ├── stock_turnover.png
│   └── slow_movers.png
│
├── dashboard/
│   ├── index.html
│   └── style.css
│
├── requirements.txt
└── README.md
```

> Update the folder names above according to your actual GitHub repository structure.

---

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Retail-Store-Data-Analysis.git
```

### 2. Navigate to the Project

```bash
cd Retail-Store-Data-Analysis
```

### 3. Install Python Dependencies

```bash
pip install pandas numpy matplotlib openpyxl
```

### 4. Configure MySQL

Create the retail database and import the SQL file:

```sql
SOURCE database/retail_database.sql;
```

Update the database connection details in the Python configuration according to your local MySQL setup.

### 5. Run the Analytics Workflow

```bash
python python/data_analysis.py
```

The workflow generates the required:

* Analytical outputs
* Charts
* Excel reports
* Dashboard data

---

## 📈 Dashboard & Reports

The project produces a visual reporting interface containing:

**KPIs → Sales Analysis → Category Performance → Monthly Trends → Inventory Analysis → Slow-Moving Products**

The dashboard is designed to provide a quick overview of retail performance while allowing detailed analysis through charts and tables.

---

## 💡 Business Use Cases

This type of analytics system can be applied to:

* 🛍️ Retail stores
* 🏪 Supermarkets
* 📦 Inventory management
* 📊 Sales performance tracking
* 📈 Demand forecasting
* 🧾 Automated business reporting
* 🔄 Stock optimization

---

## 🎯 Project Outcomes

Through this project, I developed practical experience in:

* SQL database design
* Advanced SQL querying
* Data cleaning and transformation
* Exploratory data analysis
* Business-oriented analytics
* Data visualization
* Automated reporting
* Dashboard development
* Python-based workflow automation

The project demonstrates how raw retail data can be transformed into **actionable business insights through an automated analytics pipeline**.

---

## 🔮 Future Improvements

Potential future enhancements include:

* [ ] Power BI dashboard integration
* [ ] Real-time database connectivity
* [ ] Automated email reporting
* [ ] Sales forecasting using Machine Learning
* [ ] Customer segmentation
* [ ] Profit and margin analysis
* [ ] Interactive dashboard filters
* [ ] Cloud database deployment

---

## 👩‍💻 Author

**Kirti Solanki**

Aspiring **Data Analyst** passionate about transforming data into meaningful business insights using SQL, Python, and data visualization.

### Skills Demonstrated

`SQL` `Python` `Pandas` `NumPy` `Matplotlib` `MySQL` `Excel` `Data Analysis` `Data Visualization` `Business Analytics` `Dashboard Development` `Automation`

---

## ⭐ If You Found This Project Useful

If you find this project helpful or interesting, consider giving the repository a ⭐.

Your feedback and suggestions are always welcome!

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
