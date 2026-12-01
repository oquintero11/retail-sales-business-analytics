
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned dataset
csv_path = project_folder / "data" / "superstore_cleaned.csv"
df = pd.read_csv(csv_path)

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Calculate monthly sales
monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
)

# Create monthly sales trend chart
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trends (2014–2017)")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=90)
plt.grid(True)
plt.tight_layout()

# Save chart
output_path = project_folder / "monthly_sales_trend.png"
plt.savefig(output_path, dpi=300)

plt.show()

print("Monthly sales chart saved to:", output_path)

# Calculate total profit by category
category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

# Create profit by category chart
plt.figure(figsize=(10, 6))

category_profit.plot(kind="bar")

plt.title("Total Profit by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()

# Save chart
output_path = project_folder / "profit_by_category.png"
plt.savefig(output_path, dpi=300)

plt.show()

print("Category profit chart saved to:", output_path)
# Calculate total sales by region
region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# Create regional sales chart
plt.figure(figsize=(10, 6))

region_sales.plot(kind="bar")

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()

# Save chart
output_path = project_folder / "sales_by_region.png"
plt.savefig(output_path, dpi=300)

plt.show()

print("Regional sales chart saved to:", output_path)
# Calculate average profit by discount level
discount_profit = (
    df.groupby("Discount")["Profit"]
    .mean()
)

# Create discount vs profit chart
plt.figure(figsize=(10, 6))

discount_profit.plot(kind="bar")

plt.title("Average Profit by Discount Level")
plt.xlabel("Discount")
plt.ylabel("Average Profit ($)")
plt.xticks(rotation=0)
plt.axhline(y=0, linestyle="--")
plt.grid(axis="y")
plt.tight_layout()

# Save chart
output_path = project_folder / "discount_vs_profit.png"
plt.savefig(output_path, dpi=300)

plt.show()

print("Discount analysis chart saved to:", output_path)
