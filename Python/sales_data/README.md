# Sales Data Analysis

A Python script that reads a CSV of order records, validates each row, and summarizes the results. Rows with missing or invalid values are skipped and listed in a cleaning report rather than crashing the program. It then prints revenue by region, product, and month and saves a monthly revenue bar chart with `matplotlib`.

## What It Does
- **Cleans the data:** checks for missing fields, valid dates (`YYYY-MM-DD`), numeric quantity and price, and positive quantity.
- **Reports problems:** prints the line number, order ID, and reason for every skipped row.
- **Summarizes:** total revenue, total units, and revenue by region, product, and month.
- **Charts:** saves `monthly_revenue.png`.
- **Runs from anywhere:** finds `sales_data.csv` relative to the script using `pathlib`.

## How to Run

```bash
pip install matplotlib
python Python/sales_data/analysis.py
```

The script still prints the summary if `matplotlib` is not installed, but it skips the chart.

## Sample Output

```text
=== DATA CLEANING REPORT ===
Valid rows processed : 29
Rows skipped         : 3
  - Line 25 (OrderID=1024): Missing required field(s)
  - Line 28 (OrderID=1027): Invalid value (could not convert string to float: 'N/A')
  - Line 31 (OrderID=1030): Missing required field(s)

=== SALES SUMMARY ===
Total Revenue : $29,955.00
Total Units   : 163

=== REVENUE BY REGION ===
  Ontario   : $14,075.00
  Quebec    : $10,470.00
  Alberta   : $5,410.00

=== REVENUE BY PRODUCT ===
  Laptop    : $16,150.00
  Monitor   : $6,960.00
  Keyboard  : $2,625.00
  Mouse     : $2,240.00
  Headset   : $1,980.00

=== MONTHLY REVENUE ===
  2026-01: $3,945.00
  2026-02: $3,590.00
  2026-03: $4,925.00
  2026-04: $2,935.00
  2026-05: $2,460.00
  2026-06: $2,460.00
  2026-07: $4,965.00
  2026-08: $4,675.00

Chart saved to: Python/sales_data/monthly_revenue.png
```

## Chart

![Monthly revenue bar chart](monthly_revenue.png)
