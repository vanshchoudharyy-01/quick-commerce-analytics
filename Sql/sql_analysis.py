
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "Sql" / "quick_commerce.db"
OUTPUT_DIR = BASE_DIR / "Sql" / "sql_results"

OUTPUT_DIR.mkdir(exist_ok=True)

conn = sqlite3.connect(DB_PATH)

queries = {
    "company_analysis": """
        SELECT
            Company,
            COUNT(*) AS Total_Orders,
            ROUND(SUM(Order_Value), 2) AS Total_Revenue,
            ROUND(AVG(Order_Value), 2) AS Average_Order_Value,
            ROUND(AVG(Delivery_Time_Min), 2) AS Avg_Delivery_Time,
            ROUND(AVG(Customer_Rating), 2) AS Avg_Customer_Rating
        FROM quick_commerce
        GROUP BY Company
        ORDER BY Total_Revenue DESC;
    """,

    "city_analysis": """
        SELECT
            City,
            COUNT(*) AS Total_Orders,
            ROUND(SUM(Order_Value), 2) AS Total_Revenue,
            ROUND(AVG(Order_Value), 2) AS Average_Order_Value
        FROM quick_commerce
        GROUP BY City
        ORDER BY Total_Revenue DESC;
    """,

    "category_analysis": """
        SELECT
            Product_Category,
            COUNT(*) AS Total_Orders,
            ROUND(SUM(Order_Value), 2) AS Total_Revenue
        FROM quick_commerce
        GROUP BY Product_Category
        ORDER BY Total_Revenue DESC;
    """,

    "payment_analysis": """
        SELECT
            Payment_Method,
            COUNT(*) AS Total_Orders,
            ROUND(SUM(Order_Value), 2) AS Total_Revenue
        FROM quick_commerce
        GROUP BY Payment_Method
        ORDER BY Total_Orders DESC;
    """,

    "delivery_analysis": """
        SELECT
            Company,
            ROUND(AVG(Delivery_Time_Min), 2) AS Avg_Delivery_Time,
            ROUND(AVG(Distance_Km), 2) AS Avg_Distance,
            ROUND(AVG(Delivery_Partner_Rating), 2) AS Avg_Partner_Rating
        FROM quick_commerce
        GROUP BY Company
        ORDER BY Avg_Delivery_Time ASC;
    """,

    "customer_rating_analysis": """
        SELECT
            Company,
            ROUND(AVG(Customer_Rating), 2) AS Avg_Customer_Rating,
            COUNT(*) AS Total_Orders
        FROM quick_commerce
        GROUP BY Company
        ORDER BY Avg_Customer_Rating DESC;
    """,

    "discount_analysis": """
        SELECT
            Discount_Applied,
            COUNT(*) AS Total_Orders,
            ROUND(AVG(Order_Value), 2) AS Average_Order_Value,
            ROUND(SUM(Order_Value), 2) AS Total_Revenue
        FROM quick_commerce
        GROUP BY Discount_Applied;
    """,

    "top_10_cities": """
        SELECT
            City,
            COUNT(*) AS Total_Orders,
            ROUND(SUM(Order_Value), 2) AS Total_Revenue
        FROM quick_commerce
        GROUP BY City
        ORDER BY Total_Revenue DESC
        LIMIT 10;
    """
}

print("\n========== SQL BUSINESS ANALYSIS ==========\n")

for report_name, query in queries.items():

    result = pd.read_sql_query(query, conn)

    output_path = OUTPUT_DIR / f"{report_name}.csv"
    result.to_csv(output_path, index=False)

    print(f"\n--- {report_name.upper()} ---")
    print(result.to_string(index=False))

    print(f"Saved: {output_path}")

conn.close()

print("\nAll SQL reports generated successfully!")
