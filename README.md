# Quick Commerce Analytics - India

An end-to-end data analytics project evaluating **quick commerce delivery performance, category revenue, city-level order trends, and customer satisfaction** across major Indian cities using **Python, SQL (SQLite), and Power BI**.

---

## Dashboard Preview

![Quick Commerce Power BI Dashboard](Powerbi/Screenshot%202026-12-16%20190851.png)

> *Interactive Power BI dashboard (`Powerbi/Quick Commerce Dashboard India.pbix`) featuring company comparisons, city-wise order distributions, category revenue, and delivery time metrics.*

---

## Tech Stack & Tools
* **Data Cleaning & EDA:** Python (`Pandas`, `NumPy`, `Matplotlib`, `Seaborn`)
* **Database & Querying:** SQL / SQLite (`sql_analysis.py`)
* **Data Visualization:** Microsoft Power BI Desktop
* **Version Control:** Git & GitHub

---

## Project Methodology

The analysis followed a structured 4-stage data analytics pipeline:

1. **Data Validation & Cleaning (`python/Python/data_validation.py`)**
   * Inspected raw quick commerce order records for missing values, duplicate entries, and inconsistent formatting.
   * Standardized city names, company/platform labels, payment methods, and numerical fields (discounts, delivery duration, order value).
2. **Exploratory Data Analysis (`python/eda_analysis.py`)**
   * Analyzed order distributions across cities, platforms, and product categories.
   * Generated visual insights (`screenshots/`) including revenue breakdowns, customer rating distributions, delivery time histograms, and correlation heatmaps.
3. **SQL Aggregation & Business Querying (`Sql/sql_analysis.py`)**
   * Loaded the cleaned dataset into a relational SQLite database (`quick_commerce.db`).
   * Executed SQL queries to extract granular summaries across 8 core dimensions (City, Company, Category, Delivery Time, Discounts, Payments, Customer Ratings, and Top 10 Cities) exported to `Sql/sql_results/`.
4. **Interactive Dashboarding (`Powerbi/Quick Commerce Dashboard India.pbix`)**
   * Built an executive Power BI report with dynamic slicers and KPIs to track total revenue, average delivery speed, discount impact, and platform market share.

---

## Data Dictionary

| Column / Metric | Data Type | Description |
| :--- | :--- | :--- |
| `Order_ID` | String / Int | Unique identifier for each customer order. |
| `Company` | String | Quick commerce platform name (e.g., Blinkit, Zepto, Swiggy Instamart, BigBasket). |
| `City` | String | Indian metro or tier-1/tier-2 city where the order was placed. |
| `Category` | String | Product category (e.g., Groceries, Snacks, Beverages, Personal Care). |
| `Order_Value` / `Revenue` | Float | Final transaction value of the order (in INR). |
| `Discount` | Float | Discount percentage or amount applied to the order. |
| `Delivery_Time` | Int / Float | Total time taken from order placement to doorstep delivery (in minutes). |
| `Customer_Rating` | Float | Post-delivery customer satisfaction rating (1.0 to 5.0 scale). |
| `Payment_Method` | String | Mode of payment used (UPI, Credit/Debit Card, Cash on Delivery, Wallet). |

---

## Repository Structure

```text
Quick Commerce Analytics/
├── Powerbi/
│   ├── Quick Commerce Dashboard India.pbix   # Interactive Power BI dashboard file
│   └── Screenshot 2026-12-16 190851.png      # Dashboard preview image
├── python/
│   ├── eda_analysis.py                       # Exploratory Data Analysis & chart generation
│   └── Python/
│       └── data_validation.py                # Data cleaning & schema validation script
├── Sql/
│   ├── sql_analysis.py                       # SQLite query runner script
│   └── sql_results/                          # Exported CSV summaries from SQL queries
├── screenshots/                              # EDA visual charts & summary tables
├── .gitignore                                # Excludes large raw datasets (>50MB) & temp files
└── README.md                                 # Project documentation, methodology & dictionary
```

---

## Key Analytical Highlights
* **Platform & City Performance:** Identified top-performing cities and market-leading quick commerce platforms by order volume and total revenue.
* **Delivery Speed vs. Ratings:** Evaluated how delivery time distributions correlate with customer satisfaction scores.
* **Category & Discount Impact:** Analyzed high-margin product categories and measured how promotional discounts influence order frequency.

---

## How to Run This Project
1. **Clone the repository:**
   ```bash
   git clone https://github.com/vanshchoudharyy-01/quick-commerce-analytics.git
   ```
2. **View the Dashboard:** Open `Powerbi/Quick Commerce Dashboard India.pbix` in **Microsoft Power BI Desktop**.
3. **Run Python / SQL Scripts:** Place the cleaned dataset inside `Data set/` and run `python/eda_analysis.py` or `Sql/sql_analysis.py`.

---

## Author
**Vansh Choudhary**  
GitHub: [@vanshchoudharyy-01](https://github.com/vanshchoudharyy-01)
