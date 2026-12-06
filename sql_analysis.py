
from pathlib import Path
import sqlite3
import pandas as pd

# Project directory
project_dir = Path(__file__).resolve().parent

# File paths
db_path = project_dir / "output" / "retail_analytics.db"
sql_path = project_dir / "sql" / "monthly_sales.sql"

# Read SQL query
query = sql_path.read_text(encoding="utf-8")

# Execute SQL query
with sqlite3.connect(db_path) as conn:
    monthly_sales = pd.read_sql_query(query, conn)

# Display analysis
print("\nMONTHLY SALES ANALYSIS")
print(monthly_sales.to_string(index=False))

# Save results
output_path = project_dir / "output" / "monthly_sales.csv"
monthly_sales.to_csv(output_path, index=False)

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY!")
print("Results saved at:", output_path)



# STEP 8: TOP 10 PRODUCTS ANALYSIS

top_products_query = (
    project_dir / "sql" / "top_products.sql"
).read_text(encoding="utf-8")

with sqlite3.connect(db_path) as conn:
    top_products = pd.read_sql_query(
        top_products_query, conn
    )

print("\nTOP 10 PRODUCTS BY REVENUE")
print(top_products.to_string(index=False))

# Save results for Excel dashboard
top_products_path = (
    project_dir / "output" / "top_products.csv"
)

top_products.to_csv(
    top_products_path, index=False
)

print("\nTop products analysis completed!")
print("Results saved at:", top_products_path)




# STEP 9: COUNTRY-WISE SALES ANALYSIS

country_query = (
    project_dir / "sql" / "country_sales.sql"
).read_text(encoding="utf-8")

with sqlite3.connect(db_path) as conn:
    country_sales = pd.read_sql_query(
        country_query, conn
    )

print("\nTOP 10 COUNTRIES BY REVENUE")
print(country_sales.head(10).to_string(index=False))

# Save complete country analysis
country_output = (
    project_dir / "output" / "country_sales.csv"
)

country_sales.to_csv(country_output, index=False)

print("\nCountry analysis completed!")
print("Results saved at:", country_output)




# STEP 10: CUSTOMER PURCHASING BEHAVIOUR

customer_query = (
    project_dir / "sql" / "customer_analysis.sql"
).read_text(encoding="utf-8")

with sqlite3.connect(db_path) as conn:
    customer_analysis = pd.read_sql_query(
        customer_query, conn
    )

print("\nTOP 10 CUSTOMERS BY SPENDING")
print(customer_analysis.head(10).to_string(index=False))

print("\nCUSTOMER SUMMARY")
print("Total Customers:", len(customer_analysis))

repeat_customers = (
    customer_analysis["TotalOrders"] > 1
).sum()

print("Repeat Customers:", repeat_customers)

print(
    "Repeat Customer Percentage:",
    round(
        repeat_customers / len(customer_analysis) * 100,
        2
    ),
    "%"
)

# Save full customer analysis
customer_output = (
    project_dir / "output" / "customer_analysis.csv"
)

customer_analysis.to_csv(
    customer_output,
    index=False
)

print("\nCustomer analysis completed!")
print("Results saved at:", customer_output)
