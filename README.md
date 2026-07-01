# 🛒 QuickCart 360 — E-Commerce Performance Dashboard

## 📌 Project Overview

**QuickCart 360** is an end-to-end Power BI analytics solution built for a simulated e-commerce business operating across India. It consolidates customer, product, order, and transaction-level data into a single interactive dashboard that helps stakeholders monitor revenue and profitability, understand customer value and behavior, and evaluate product and regional performance.

The dashboard answers key business questions such as: *Which categories and products drive the most profit? Who are our highest-value customers? Which states and cities generate the most revenue? How efficient is our delivery and coupon strategy?* It is designed to support data-driven decisions for marketing, merchandising, and operations teams.

---

## ✨ Key Features & Insights

- **Executive KPIs** — Total Revenue, Total Profit, Total Customers, and Total Orders surfaced at a glance for leadership reporting.
- **Revenue & Profit Trends** — Month-over-month revenue trend line to track seasonality and growth trajectory.
- **Category Performance** — Revenue and profit contribution broken down by product category (Fashion, Electronics, Home & Kitchen, Beauty, Books).
- **Customer Intelligence** — Top 10 customers by Customer Lifetime Value (CLV), customer distribution by gender and age group, and acquisition channel effectiveness (Google Ads, Instagram, Referral, Facebook, YouTube).
- **Geographic Analysis** — Top-performing states and cities by revenue and customer count, enabling regional expansion and targeting decisions.
- **Product & Brand Deep Dive** — Top 10 products by revenue and profit, brand-wise sales mix, and category-level profitability.
- **Operational Metrics** — Average delivery days, average discount percentage, coupon usage rate, and order status breakdown (Delivered / Cancelled / Returned).
- **Payment Behavior** — Order distribution across payment methods (UPI, Credit Card, Debit Card, Wallet, COD).
- **Fully Interactive** — Cross-filtering visuals let users slice every page by category, state, city, or time period.

---

## 🏗️ Data Architecture & Model

### Data Sources
The dataset is a synthetically generated e-commerce dataset (created via a Python/Faker script, `generate_dataset.py`) and loaded into a **SQL Server database (`quickcart360`)**, from which Power BI connects using native SQL Server / `Sql.Databases()` queries in Power Query. The source consists of four core tables:

| Table | Description | Approx. Rows |
|---|---|---|
| `customers` | Customer demographics, location, and acquisition channel | 10,000 |
| `products` | Product catalog with category, brand, cost, and selling price | 1,000 |
| `orders` | Order-level transaction data (date, payment method, status, delivery) | 50,000 |
| `order_items` | Line-item detail per order (product, quantity, discount) | 100,000 |

### Data Model — Star Schema

The model follows a classic **Star Schema** design, optimized for analytical (OLAP) querying and fast aggregation in DAX:

- **Fact Table:** `order_items` (transaction-grain, one row per product per order)
- **Bridge/Fact Table:** `orders` (order-grain header data)
- **Dimension Tables:** `customers`, `products`
- **Supporting Table:** A dedicated **Measures Table** (a disconnected table used purely to organize all DAX measures)
- **Date Tables:** Auto-generated local date hierarchy tables for time intelligence

```
customers (dim) ──1:M──> orders (fact) ──1:M──> order_items (fact)
                                                        │
products (dim) ─────────────────────1:M────────────────┘
```

**Relationships:**

| From Table | From Column | To Table | To Column | Cardinality |
|---|---|---|---|---|
| `orders` | `customer_id` | `customers` | `customer_id` | Many-to-One |
| `order_items` | `order_id` | `orders` | `order_id` | Many-to-One |
| `order_items` | `product_id` | `products` | `product_id` | Many-to-One |

> 📸 **[Insert screenshot of the Model View / relationship diagram from Power BI here]**

---

## 🧮 DAX & Key Calculations

The report contains **15 dedicated DAX measures**, organized inside a central `Measures Table`. Below are the most business-critical ones:

### 1. Total Revenue
Calculates gross revenue by multiplying quantity sold by each product's selling price across every order line item.

```dax
Total Revenue =
SUMX(
    order_items,
    order_items[quantity] * RELATED(products[selling_price])
)
```

### 2. Total Profit
Computes true profitability by applying the per-unit margin (selling price minus cost price) across all sold quantities — not just top-line revenue.

```dax
Total Profit =
SUMX(
    order_items,
    order_items[quantity] *
    (
        RELATED(products[selling_price])
        - RELATED(products[cost_price])
    )
)
```

### 3. Product Revenue (Discount-Adjusted)
A more precise revenue measure that factors in line-item discounts, giving a true net-of-discount view of sales performance — used for realistic product-level reporting.

```dax
Product Revenue =
SUMX(
    order_items,
    RELATED(products[selling_price]) *
    order_items[quantity] *
    (1 - order_items[discount_percentage] / 100)
)
```

### 4. Coupon Usage %
A conversion-style KPI that measures what percentage of total orders redeemed a coupon, calculated using `CALCULATE` with a boolean filter over `COUNTROWS`.

```dax
Coupon Usage % =
DIVIDE(
    CALCULATE(
        COUNTROWS(orders),
        orders[coupon_used] = TRUE()
    ),
    COUNTROWS(orders)
) * 100
```

### 5. Revenue per Customer
A simple but powerful efficiency metric derived by dividing two other measures — demonstrating measure-branching/reusability in the model.

```dax
Revenue per Customer =
DIVIDE([Total Revenue], [Total Customers])
```

> Additional measures in the model include `Customer Lifetime Value`, `Product Profit`, `Average Delivery Days`, `Average Discount %`, `Total States`, `Total Cities`, and `Revenue per State`.

---

## 📊 Dashboard Design & Pages

The report consists of **4 interactive pages**, each targeted at a different audience and decision-making need.

### 1️⃣ Executive Overview
High-level summary for leadership reporting.
- KPI cards: Total Revenue, Total Profit, Total Customers, Total Orders
- **Monthly Revenue Trend** — line chart tracking revenue seasonality across the year
- **Revenue by Category** — horizontal bar chart ranking category performance
- **Profit Contribution by Category** — donut chart showing each category's share of total profit

> 📸 **[Insert screenshot: Page 1 – Executive Overview]**

### 2️⃣ Customer Insights
Deep dive into customer value, demographics, and acquisition.
- **Top 10 Customers by CLV** — bar chart ranking highest-value customers
- **Top 10 States by Customer Count** — geographic customer concentration
- **Customer Distribution by Gender** — donut chart (Male vs. Female split)
- **Customer Acquisition by Channel** — donut chart across Google Ads, Instagram, Referral, Facebook, YouTube
- **Customer Distribution by Age Group** — column chart across 18-25, 26-35, 36-45, 46+ segments

> 📸 **[Insert screenshot: Page 2 – Customer Insights]**

### 3️⃣ Order & Product Analytics
Operational and merchandising performance.
- KPI cards: Total Products, Average Delivery Days, Average Discount %, Coupon Usage %
- **Top 10 Products by Revenue** and **Top 10 Products by Profit** — side-by-side bar charts
- **Orders by Payment Method** — donut chart (UPI, Credit Card, Debit Card, Wallet, COD)
- **Orders by Status** — donut chart showing Delivered / Cancelled / Returned split

> 📸 **[Insert screenshot: Page 3 – Order & Product Analytics]**

### 4️⃣ Geographic & Brand Performance
Regional expansion and brand-mix analysis.
- KPI cards: Total States, Total Cities, Revenue per Customer, Revenue per State
- **Top 10 States by Revenue** and **Top 10 Cities by Revenue** — bar charts
- **Sales by Brand** — donut chart across all 10 brands in the catalog
- **Revenue by Category** — consistent cross-page category comparison

> 📸 **[Insert screenshot: Page 4 – Geographic & Brand Performance]**

---

## 🚀 How to Use / Installation

### Prerequisites
- [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free, Windows only)
- Access to a SQL Server instance (or willingness to repoint the data source to the provided CSVs)

### Steps

1. **Clone or download this repository** to your local machine.
2. **Set up the data source** — choose one of the following:
   - **Option A (recommended for quick preview):** Load the provided CSV files (`customers.csv`, `products.csv`, `orders.csv`, `order_items.csv`) directly using Power BI's *Get Data → Text/CSV* connector, then remap each query in Power Query Editor to point to the CSVs instead of SQL Server.
   - **Option B (full replica):** Restore the schema using the provided `.sql` scripts (`customers_table.sql`, `products_table.sql`, `orders_table.sql`, `order_items_table.sql`) into a local SQL Server instance named `quickcart360`, then import the CSVs into their respective tables.
3. **Open `QuickCart_360.pbix`** in Power BI Desktop.
4. If prompted, update the data source credentials/server name under **Home → Transform Data → Data Source Settings**.
5. Click **Refresh** on the Home ribbon to pull the latest data into the model.
6. Explore the 4 report pages using the tabs at the bottom of the canvas. Use slicers and cross-filtering (click any bar/segment) to drill into specific categories, states, or time periods.
7. *(Optional)* Publish to the [Power BI Service](https://app.powerbi.com) via **Home → Publish** to share the dashboard online or schedule automatic data refresh.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Power BI Desktop** | Report building, data modeling, and visualization |
| **DAX (Data Analysis Expressions)** | Business logic and calculated measures |
| **Power Query (M)** | Data ingestion and transformation (ETL) |
| **SQL Server / T-SQL** | Backend relational database and source queries |
| **Python (Faker, Pandas)** | Synthetic dataset generation (`generate_dataset.py`) |

---

## 📁 Repository Structure

```
QuickCart-360/
├── QuickCart_360.pbix          # Main Power BI report file
├── generate_dataset.py          # Python script used to generate synthetic data
├── customers.csv
├── products.csv
├── orders.csv
├── order_items.csv
├── customers_table.sql          # DDL for customers table
├── products_table.sql           # DDL for products table
├── orders_table.sql             # DDL for orders table
├── order_items_table.sql        # DDL + sample analytical SQL queries
├── screenshots/
│   ├── 01-executive-overview.png
│   ├── 02-customer-insights.png
│   ├── 03-order-product-analytics.png
│   └── 04-geographic-brand-performance.png
└── README.md
```

---

## 📄 License & Notes

This project uses a synthetically generated dataset (created via the `Faker` Python library) for demonstration and portfolio purposes only. All customer names, transaction values, and figures are fictional and do not represent real business data.
