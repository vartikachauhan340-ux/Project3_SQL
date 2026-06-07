import pandas as pd
import sqlite3

# Load Excel File
df = pd.read_excel("Dataset for Data Analytics (2).xlsx")

# Create Database
conn = sqlite3.connect("project3.db")

# Store Data in SQL Table
df.to_sql("orders", conn, if_exists="replace", index=False)

# 1. View First Records
print("\n===== FIRST 5 RECORDS =====")
print(pd.read_sql_query("""
SELECT *
FROM orders
LIMIT 5
""", conn))

# 2. Total Orders
print("\n===== TOTAL ORDERS =====")
print(pd.read_sql_query("""
SELECT COUNT(*) AS Total_Orders
FROM orders
""", conn))

# 3. Total Revenue
print("\n===== TOTAL REVENUE =====")
print(pd.read_sql_query("""
SELECT SUM(TotalPrice) AS Total_Revenue
FROM orders
""", conn))

# 4. Average Order Value
print("\n===== AVERAGE ORDER VALUE =====")
print(pd.read_sql_query("""
SELECT AVG(TotalPrice) AS Average_Order_Value
FROM orders
""", conn))

# 5. Top 10 Expensive Orders
print("\n===== TOP 10 EXPENSIVE ORDERS =====")
print(pd.read_sql_query("""
SELECT OrderID, Product, TotalPrice
FROM orders
ORDER BY TotalPrice DESC
LIMIT 10
""", conn))

# 6. Orders Above 2000
print("\n===== ORDERS ABOVE 2000 =====")
print(pd.read_sql_query("""
SELECT OrderID, Product, TotalPrice
FROM orders
WHERE TotalPrice > 2000
""", conn))

# 7. Product Wise Analysis
print("\n===== PRODUCT WISE SALES =====")
print(pd.read_sql_query("""
SELECT Product,
       COUNT(*) AS Total_Orders,
       SUM(TotalPrice) AS Revenue,
       AVG(TotalPrice) AS Avg_Order_Value
FROM orders
GROUP BY Product
ORDER BY Revenue DESC
""", conn))

# 8. Payment Method Analysis
print("\n===== PAYMENT METHOD ANALYSIS =====")
print(pd.read_sql_query("""
SELECT PaymentMethod,
       COUNT(*) AS Orders
FROM orders
GROUP BY PaymentMethod
ORDER BY Orders DESC
""", conn))

# 9. Order Status Analysis
print("\n===== ORDER STATUS ANALYSIS =====")
print(pd.read_sql_query("""
SELECT OrderStatus,
       COUNT(*) AS Total
FROM orders
GROUP BY OrderStatus
ORDER BY Total DESC
""", conn))

# 10. Referral Source Analysis
print("\n===== REFERRAL SOURCE ANALYSIS =====")
print(pd.read_sql_query("""
SELECT ReferralSource,
       COUNT(*) AS Orders
FROM orders
GROUP BY ReferralSource
ORDER BY Orders DESC
""", conn))

conn.close()

print("\nPROJECT 3 COMPLETED SUCCESSFULLY")