
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. PROJECT SETUP
# ==========================================

BASE_DIR = Path.cwd()

DATA_PATH = BASE_DIR / "Data set" / "quick_commerce_data_modified_cleaned.csv"

OUTPUT_DIR = BASE_DIR / "screenshots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# ==========================================
# 2. LOAD DATA
# ==========================================

print("\nLoading Quick Commerce Dataset...")

df = pd.read_csv(DATA_PATH)

print("Dataset Loaded Successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# ==========================================
# 3. KEY BUSINESS KPIs
# ==========================================

total_orders = df["Order_ID"].nunique()
total_revenue = df["Order_Value"].sum()
avg_order_value = df["Order_Value"].mean()
avg_delivery_time = df["Delivery_Time_Min"].mean()
avg_customer_rating = df["Customer_Rating"].mean()
avg_delivery_rating = df["Delivery_Partner_Rating"].mean()

print("\n========== BUSINESS KPIs ==========")

print("Total Orders:", total_orders)
print("Total Revenue: ₹", round(total_revenue, 2))
print("Average Order Value: ₹", round(avg_order_value, 2))
print("Average Delivery Time:", round(avg_delivery_time, 2), "minutes")
print("Average Customer Rating:", round(avg_customer_rating, 2))
print("Average Delivery Partner Rating:", round(avg_delivery_rating, 2))

# ==========================================
# 4. COMPANY PERFORMANCE
# ==========================================

company_analysis = df.groupby("Company").agg(
    Total_Orders=("Order_ID", "nunique"),
    Total_Revenue=("Order_Value", "sum"),
    Average_Order_Value=("Order_Value", "mean"),
    Average_Delivery_Time=("Delivery_Time_Min", "mean"),
    Average_Customer_Rating=("Customer_Rating", "mean")
).round(2).sort_values("Total_Revenue", ascending=False)

print("\n========== COMPANY PERFORMANCE ==========")
print(company_analysis.to_string())

company_analysis.to_csv(
    OUTPUT_DIR / "company_performance.csv"
)

# ==========================================
# 5. CITY PERFORMANCE
# ==========================================

city_analysis = df.groupby("City").agg(
    Total_Orders=("Order_ID", "nunique"),
    Total_Revenue=("Order_Value", "sum"),
    Average_Order_Value=("Order_Value", "mean"),
    Average_Delivery_Time=("Delivery_Time_Min", "mean")
).round(2).sort_values("Total_Revenue", ascending=False)

print("\n========== CITY PERFORMANCE ==========")
print(city_analysis.to_string())

city_analysis.to_csv(
    OUTPUT_DIR / "city_performance.csv"
)

# ==========================================
# 6. PRODUCT CATEGORY ANALYSIS
# ==========================================

category_analysis = df.groupby("Product_Category").agg(
    Total_Orders=("Order_ID", "nunique"),
    Total_Revenue=("Order_Value", "sum"),
    Average_Order_Value=("Order_Value", "mean")
).round(2).sort_values("Total_Revenue", ascending=False)

print("\n========== CATEGORY PERFORMANCE ==========")
print(category_analysis.to_string())

category_analysis.to_csv(
    OUTPUT_DIR / "category_performance.csv"
)

# ==========================================
# 7. PAYMENT METHOD ANALYSIS
# ==========================================

payment_analysis = df.groupby("Payment_Method").agg(
    Total_Orders=("Order_ID", "nunique"),
    Total_Revenue=("Order_Value", "sum")
).round(2).sort_values("Total_Orders", ascending=False)

print("\n========== PAYMENT ANALYSIS ==========")
print(payment_analysis.to_string())

# ==========================================
# 8. DISCOUNT ANALYSIS
# ==========================================

discount_analysis = df.groupby("Discount_Applied").agg(
    Total_Orders=("Order_ID", "nunique"),
    Average_Order_Value=("Order_Value", "mean"),
    Average_Customer_Rating=("Customer_Rating", "mean")
).round(2)

print("\n========== DISCOUNT ANALYSIS ==========")
print(discount_analysis.to_string())

# ==========================================
# 9. VISUALIZATION 1: COMPANY REVENUE
# ==========================================

plt.figure(figsize=(12, 6))

sns.barplot(
    data=company_analysis.reset_index(),
    x="Company",
    y="Total_Revenue"
)

plt.title("Total Revenue by Company")
plt.xlabel("Company")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "company_revenue.png", dpi=300)
plt.close()

# ==========================================
# 10. VISUALIZATION 2: CITY ORDERS
# ==========================================

plt.figure(figsize=(12, 6))

sns.barplot(
    data=city_analysis.reset_index(),
    x="City",
    y="Total_Orders"
)

plt.title("Total Orders by City")
plt.xlabel("City")
plt.ylabel("Number of Orders")
plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "city_orders.png", dpi=300)
plt.close()

# ==========================================
# 11. VISUALIZATION 3: CATEGORY REVENUE
# ==========================================

plt.figure(figsize=(12, 6))

sns.barplot(
    data=category_analysis.reset_index(),
    x="Product_Category",
    y="Total_Revenue"
)

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "category_revenue.png", dpi=300)
plt.close()

# ==========================================
# 12. VISUALIZATION 4: DELIVERY TIME
# ==========================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Delivery_Time_Min",
    bins=30,
    kde=True
)

plt.title("Delivery Time Distribution")
plt.xlabel("Delivery Time (Minutes)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "delivery_time_distribution.png", dpi=300)
plt.close()

# ==========================================
# 13. VISUALIZATION 5: CUSTOMER RATINGS
# ==========================================

plt.figure(figsize=(9, 6))

sns.countplot(
    data=df,
    x="Customer_Rating"
)

plt.title("Customer Rating Distribution")
plt.xlabel("Customer Rating")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "customer_ratings.png", dpi=300)
plt.close()

# ==========================================
# 14. VISUALIZATION 6: CORRELATION
# ==========================================

numeric_columns = [
    "Customer_Age",
    "Order_Value",
    "Delivery_Time_Min",
    "Distance_Km",
    "Items_Count",
    "Customer_Rating",
    "Delivery_Partner_Rating",
    "Discount_Applied"
]

plt.figure(figsize=(12, 8))

sns.heatmap(
    df[numeric_columns].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Quick Commerce Correlation Analysis")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=300)
plt.close()

# ==========================================
# 15. TOP BUSINESS INSIGHTS
# ==========================================

print("\n========== TOP BUSINESS INSIGHTS ==========")

print(
    "Highest Revenue Company:",
    company_analysis.index[0]
)

print(
    "Highest Revenue City:",
    city_analysis.index[0]
)

print(
    "Top Revenue Category:",
    category_analysis.index[0]
)

print(
    "Most Used Payment Method:",
    payment_analysis.index[0]
)

print("\nAll EDA reports and charts generated successfully!")
print("Output Folder:", OUTPUT_DIR)
