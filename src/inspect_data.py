
import pandas as pd
from pathlib import Path

# Locate and load dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

# Convert date columns into datetime format
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Create a shipping duration column
df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# Create a profit margin column
df["Profit Margin"] = df["Profit"] / df["Sales"]

# Display cleaned data information
print("\n--- UPDATED DATA TYPES ---")
print(df.dtypes)

print("\n--- NEW COLUMNS ---")
print(df[["Order Date", "Ship Date", "Shipping Days", "Profit Margin"]].head())

print("\n--- DATASET OVERVIEW ---")
print("Rows and columns:", df.shape)
print("Missing values:", df.isnull().sum().sum())

# Save cleaned dataset
output_path = project_folder / "data" / "superstore_cleaned.csv"
df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved to:", output_path)
