[# Retail Sales Analysis (SQL + Python + Power BI)

## Project Overview

This project is my first end-to-end data analysis project, built as part of my journey to become a Data Analyst.

The objective is to analyze retail sales data and extract meaningful insights related to revenue performance, customer behavior, and product profitability.

This project follows a complete data workflow using SQL for data transformation, Python for data extraction, and Power BI for visualization.

---

## Data Pipeline

The project is structured as follows:

* SQL (PostgreSQL): data cleaning and transformation
* Python (Pandas, SQLAlchemy): data extraction and automation
* Power BI: dashboard creation and data visualization

The final datasets are exported as CSV files and used in Power BI.

---

## Dashboard Overview

The Power BI dashboard is divided into three main sections:

### Overview

* Revenue trends over time
* Key performance indicators (Total Revenue, Total Orders, Average Order Value)
* Revenue distribution by country

### Customer Analysis

* Top customers by revenue
* Relationship between number of orders and total revenue
* Identification of high-value customers

### Product Analysis

* Top products by revenue
* Revenue per order analysis
* Identification of outliers and product performance differences

---

## Key Insights

* Revenue shows strong seasonality, with a peak between September and November and a significant decline in December.
* Revenue is concentrated among a small number of customers, indicating a high dependency on key accounts.
* Some customers generate high revenue with very few orders, suggesting bulk purchasing behavior typical of B2B clients.
* The business is heavily dependent on the UK market, with limited geographic diversification.
* Certain products present unusually high revenue per order, likely driven by exceptional transactions rather than regular demand.

---

## Business Recommendations

* Reduce dependency on a small number of customers by acquiring additional high-value clients
* Target B2B customers to replicate high-revenue purchasing behavior
* Expand into other markets such as France and Germany
* Investigate product outliers to determine whether they represent opportunities or anomalies
* Adjust marketing strategy to account for seasonal variations in revenue

---

## Learning Objective

This project was developed to practice and demonstrate core data analyst skills:

* Data extraction and transformation using SQL
* Data processing with Python (Pandas)
* Data visualization and communication using Power BI

It demonstrates the ability to complete a full data analysis workflow from raw data to business insights.

---

## Project Structure

project/
│
├── sql/
│   ├── setup/
│   └── analysis/
│
├── python/
│   ├── extract_data.py
│   └── analysis.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── powerbi/
│   └── dashboard.pbix
│
└── README.md

---

## Setup

1. Clone the repository
2. Create a `.env` file at the project root with the following variables:

DB_HOST=localhost
DB_PORT=5432
DB_USER=your_user
DB_PASSWORD=your_password
DB_NAME=online_retail

3. Run the Python extraction script:

python extract_data.py

4. Open the Power BI dashboard file
