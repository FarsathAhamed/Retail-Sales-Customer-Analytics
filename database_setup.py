
from pathlib import Path
import sqlite3
import pandas as pd

# Project paths
project_dir = Path(__file__).resolve().parent
csv_path = project_dir / "output" / "cleaned_sales.csv"
db_path = project_dir / "output" / "retail_analytics.db"

# Load cleaned sales data
df = pd.read_csv(
    csv_path,
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string",
        "CustomerID": "Int64"
    }
)

print("CSV records loaded:", len(df))

# Create SQLite database
conn = sqlite3.connect(db_path)

# Import data into sales table
df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False,
    chunksize=10000
)

# Create indexes for faster queries
conn.execute(
    "CREATE INDEX IF NOT EXISTS idx_customer "
    "ON sales(CustomerID)"
)
conn.execute(
    "CREATE INDEX IF NOT EXISTS idx_date "
    "ON sales(InvoiceDate)"
)
conn.commit()

# Verify database using SQL
query = """
SELECT
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT CustomerID) AS unique_customers,
    ROUND(SUM(Revenue), 2) AS total_revenue
FROM sales;
"""

result = pd.read_sql_query(query, conn)

print("\nSQL DATABASE CREATED SUCCESSFULLY!")
print("\nDatabase summary:")
print(result.to_string(index=False))
print("\nDatabase saved at:", db_path)

conn.close()
