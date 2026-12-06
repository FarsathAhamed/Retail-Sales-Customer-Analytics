
from pathlib import Path
import pandas as pd

project_dir = Path(__file__).resolve().parent
file_path = project_dir / "Data" / "Online Retail.xlsx"

df = pd.read_excel(file_path)

print("Dataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())



# STEP 5: CLEAN RETAIL DATA

# Keep the original dataset unchanged
clean = df.copy()

# Standardize column types
clean["InvoiceNo"] = clean["InvoiceNo"].astype(str)
clean["InvoiceDate"] = pd.to_datetime(
    clean["InvoiceDate"], errors="coerce"
)

# Inspect returns and invalid transactions
cancellations = clean["InvoiceNo"].str.upper().str.startswith("C")

print("\nCancelled invoice rows:", cancellations.sum())
print("Non-positive quantity rows:", (clean["Quantity"] <= 0).sum())
print("Non-positive price rows:", (clean["UnitPrice"] <= 0).sum())

# Remove exact duplicates (documented cleaning assumption)
clean = clean.drop_duplicates()

# Keep valid, positive sales transactions
clean = clean[
    (~clean["InvoiceNo"].str.upper().str.startswith("C"))
    & (clean["Quantity"] > 0)
    & (clean["UnitPrice"] > 0)
    & clean["InvoiceDate"].notna()
    & clean["Description"].notna()
].copy()

# Clean product descriptions
clean["Description"] = clean["Description"].str.strip()
clean = clean[clean["Description"] != ""].copy()

# Calculate sales revenue
clean["Revenue"] = clean["Quantity"] * clean["UnitPrice"]

# Dataset for customer-level analysis
customers = clean.dropna(subset=["CustomerID"]).copy()
customers["CustomerID"] = customers["CustomerID"].astype("Int64")

# Save both cleaned datasets
output_dir = project_dir / "output"
output_dir.mkdir(exist_ok=True)

clean.to_csv(output_dir / "cleaned_sales.csv", index=False)
customers.to_csv(output_dir / "customer_sales.csv", index=False)

print("\nDATA CLEANING COMPLETED")
print("Cleaned sales rows:", len(clean))
print("Customer analysis rows:", len(customers))
print("Total sales revenue:", round(clean["Revenue"].sum(), 2))
print("Unique customers:", customers["CustomerID"].nunique())
print("Files saved in:", output_dir)
