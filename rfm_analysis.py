
from pathlib import Path
import pandas as pd
import numpy as np

# STEP 11: RFM CUSTOMER SEGMENTATION

project_dir = Path(__file__).resolve().parent
output_dir = project_dir / "output"

# Load customer-level sales data
sales = pd.read_csv(
    output_dir / "customer_sales.csv",
    dtype={
        "InvoiceNo": "string",
        "CustomerID": "Int64"
    },
    parse_dates=["InvoiceDate"]
)

# Remove invalid customer records
sales = sales.dropna(
    subset=["CustomerID", "InvoiceDate", "Revenue"]
)

# Analysis date: one day after final recorded purchase
snapshot_date = sales["InvoiceDate"].max() + pd.Timedelta(days=1)

# Calculate customer-level RFM metrics
rfm = sales.groupby("CustomerID").agg(
    LastPurchase=("InvoiceDate", "max"),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Revenue", "sum")
).reset_index()

# Recency = days since last purchase
rfm["Recency"] = (
    snapshot_date - rfm["LastPurchase"]
).dt.days

# Percentile-based scores from 1 to 5
# Higher scores always indicate stronger customer activity
rfm["R_Score"] = 6 - np.ceil(
    rfm["Recency"].rank(method="average", pct=True) * 5
).astype(int)

rfm["F_Score"] = np.ceil(
    rfm["Frequency"].rank(method="average", pct=True) * 5
).astype(int)

rfm["M_Score"] = np.ceil(
    rfm["Monetary"].rank(method="average", pct=True) * 5
).astype(int)

# Combine RFM scores
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

# Define customer segments
conditions = [
    (rfm["R_Score"] >= 4)
    & (rfm["F_Score"] >= 4)
    & (rfm["M_Score"] >= 4),

    (rfm["R_Score"] >= 3)
    & (rfm["F_Score"] >= 4),

    (rfm["R_Score"] >= 4)
    & (rfm["F_Score"].between(2, 3)),

    (rfm["R_Score"] >= 4)
    & (rfm["F_Score"] == 1),

    (rfm["R_Score"] <= 2)
    & (rfm["F_Score"] >= 3),

    (rfm["R_Score"] <= 2)
    & (rfm["F_Score"] <= 2)
]

segments = [
    "Champions",
    "Loyal Customers",
    "Potential Loyalists",
    "New Customers",
    "At Risk",
    "Hibernating"
]

rfm["Segment"] = np.select(
    conditions,
    segments,
    default="Regular Customers"
)

# Customer segment summary
summary = rfm.groupby("Segment", as_index=False).agg(
    Customers=("CustomerID", "count"),
    Revenue=("Monetary", "sum")
)

summary["CustomerSharePct"] = (
    summary["Customers"] / len(rfm) * 100
).round(2)

summary["Revenue"] = summary["Revenue"].round(2)

summary = summary.sort_values(
    "Customers", ascending=False
)

# Display results
print("\nRFM CUSTOMER SEGMENTATION")
print("Analysis Date:", snapshot_date.date())
print("Total Customers:", len(rfm))

print("\nCUSTOMER SEGMENT SUMMARY")
print(summary.to_string(index=False))

print("\nTOP 10 CHAMPION CUSTOMERS")
champions = rfm[rfm["Segment"] == "Champions"]

print(
    champions.sort_values(
        "Monetary", ascending=False
    )[
        [
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Score"
        ]
    ].head(10).to_string(index=False)
)

# Save files
rfm.to_csv(
    output_dir / "rfm_customers.csv",
    index=False
)

summary.to_csv(
    output_dir / "rfm_segment_summary.csv",
    index=False
)

print("\nRFM ANALYSIS COMPLETED SUCCESSFULLY!")
print("Files saved in:", output_dir)
