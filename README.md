# Retail Sales & Customer Analytics

**End-to-end portfolio project using Python, SQL (SQLite), RFM segmentation, and Microsoft Excel.**

This project analyzes the [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online-retail) (December 2010–December 2011) to explore positive-sales performance, product demand, geographic markets, purchasing behavior, and customer segments.

## Dashboard

An Excel dashboard presents four KPIs, monthly revenue, top merchandise products, leading international markets (excluding the dominant UK market for readability), and RFM customer segments.

![Retail sales and customer analytics dashboard](screenshots/retail-dashboard.png)

## Key findings

| Metric | Result |
|---|---:|
| Positive sales revenue | **£10.64M** |
| Distinct orders | **19,960** |
| Identified customers | **4,338** |
| Customers with multiple orders | **65.58%** |
| UK share of positive sales revenue | **84.6%** |
| Champions' share of *identified-customer* revenue | **63.5%** |
| Peak monthly positive revenue | **November 2011, ~£1.50M** |

**Definitions:** Orders are distinct invoice numbers, not invoice line items. Revenue excludes cancellations/returns and nonpositive sales amounts. Customer analysis excludes records without a CustomerID. The 65.58% figure represents the share of identified customers with more than one order during the observation period—not a cohort retention rate. RFM segments are rules-based, not churn predictions. December 2011 is a partial month (through December 9).

## Tools and approach

- **Python (pandas, NumPy):** data inspection, cleaning, positive-sales revenue calculations, and customer segmentation
- **SQLite / SQL:** monthly sales, top products, countries, and customer purchasing behavior
- **Excel / Power Query:** imported SQL summary exports, KPI cards, and a presentation-ready dashboard
- **RFM:** recency, frequency, monetary scoring with a snapshot date of **2011-12-10**

## Project structure

```text
Retail-Sales-Customer-Analytics/
├── Data/                         # Local original dataset; not committed
├── sql/
│   ├── monthly_sales.sql
│   ├── top_products.sql
│   ├── country_sales.sql
│   └── customer_analysis.sql
├── output/                       # Generated files; large files excluded by .gitignore
├── screenshots/
│   └── retail-dashboard.png
├── data_cleaning.py
├── database_setup.py
├── sql_analysis.py
├── rfm_analysis.py
├── Retail_Sales_Analytics_Dashboard.xlsx
├── Retail_Sales_Analytics_Dashboard.pdf
├── requirements.txt
└── README.md
```

## Reproduce the analysis

1. Download `Online Retail.xlsx` from the UCI dataset page and place it at `Data/Online Retail.xlsx`.
2. Create and activate a Python virtual environment, then install the packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. From the project root, run in this order:

   ```bash
   python data_cleaning.py
   python database_setup.py
   python sql_analysis.py
   python rfm_analysis.py
   ```

4. Open `Retail_Sales_Analytics_Dashboard.xlsx` in Excel. If prompted, update the five CSV Power Query source paths to the newly generated files in `output/`, then use **Data → Refresh All**. Excel refresh does **not** rerun the Python scripts.

## Data source and limitations

Dataset: [UCI Online Retail (ID 352)](https://archive.ics.uci.edu/dataset/352/online-retail). Values are expressed in **GBP (£)**. This historical dataset should not be interpreted as reflecting the current retail market. Positive-sales reporting intentionally excludes returns/cancellations; merchandise rankings omit known postage and manual-charge stock codes. Large or unusual bulk purchases remain in the reported data.

---

*Portfolio project for demonstrating data analytics, SQL querying, RFM segmentation, and Excel dashboard development.*
