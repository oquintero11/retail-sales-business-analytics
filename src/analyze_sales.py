
import sqlite3
from pathlib import Path
import pandas as pd

# Connect to database
project_folder = Path(__file__).resolve().parent.parent
database_path = project_folder / "data" / "superstore.db"

connection = sqlite3.connect(database_path)

# Q1: What are total sales and total profit?
query = """
SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM orders;
"""

results = pd.read_sql_query(query, connection)

print("\n--- OVERALL BUSINESS PERFORMANCE ---")
print(results)


# Q2: Sales and profit by product category
query = """
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS Profit_Margin
FROM orders
GROUP BY Category
ORDER BY Total_Sales DESC;
"""

results = pd.read_sql_query(query, connection)

print("\n--- PERFORMANCE BY CATEGORY ---")
print(results)


# Q3: Sales and profit by region
query = """
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS Profit_Margin
FROM orders
GROUP BY Region
ORDER BY Total_Profit DESC;
"""

results = pd.read_sql_query(query, connection)

print("\n--- PERFORMANCE BY REGION ---")
print(results)


# Q4: Top 10 most profitable products
query = """
SELECT
    "Product Name",
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY "Product Name"
ORDER BY Total_Profit DESC
LIMIT 10;
"""

results = pd.read_sql_query(query, connection)

print("\n--- TOP 10 MOST PROFITABLE PRODUCTS ---")
print(results.to_string(index=False))


# Q5: Analyze the relationship between discounts and profit
query = """
SELECT
    Discount,
    COUNT(*) AS Number_of_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM orders
GROUP BY Discount
ORDER BY Discount;
"""

results = pd.read_sql_query(query, connection)

print("\n--- DISCOUNT VS. PROFIT ANALYSIS ---")
print(results.to_string(index=False))


# Q6: Shipping performance analysis
query = """
SELECT
    "Ship Mode",
    COUNT(*) AS Number_of_Orders,
    ROUND(AVG("Shipping Days"), 2) AS Average_Shipping_Days,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY "Ship Mode"
ORDER BY Average_Shipping_Days;
"""

results = pd.read_sql_query(query, connection)

print("\n--- SHIPPING PERFORMANCE ---")
print(results.to_string(index=False))


# Q7: Top 10 customers by sales
query = """
SELECT
    "Customer Name",
    COUNT(DISTINCT "Order ID") AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY "Customer ID", "Customer Name"
ORDER BY Total_Sales DESC
LIMIT 10;
"""

results = pd.read_sql_query(query, connection)

print("\n--- TOP 10 CUSTOMERS ---")
print(results.to_string(index=False))


# Q8: Monthly sales and profit trends
query = """
SELECT
    strftime('%Y-%m', "Order Date") AS Month,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM orders
GROUP BY Month
ORDER BY Month;
"""

results = pd.read_sql_query(query, connection)

print("\n--- MONTHLY SALES TRENDS ---")
print(results.to_string(index=False))

# Q9: Yearly sales and profit trends
query = """
SELECT
    strftime('%Y', "Order Date") AS Year,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS Profit_Margin
FROM orders
GROUP BY Year
ORDER BY Year;
"""

results = pd.read_sql_query(query, connection)

print("\n--- YEARLY BUSINESS PERFORMANCE ---")
print(results.to_string(index=False))

connection.close()








