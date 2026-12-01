
import pandas as pd
import sqlite3
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

csv_path = project_folder / "data" / "superstore_cleaned.csv"
df = pd.read_csv(csv_path)

database_path = project_folder / "data" / "superstore.db"
connection = sqlite3.connect(database_path)

df.to_sql("orders", connection, if_exists="replace", index=False)

result = pd.read_sql_query(
    "SELECT COUNT(*) AS total_rows FROM orders",
    connection
)

print("Database created successfully!")
print("Total records in SQL database:", result.iloc[0]["total_rows"])

connection.close()


