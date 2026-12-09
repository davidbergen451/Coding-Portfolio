# Sales Data Analysis

A Python script that cleans raw CSV order records, handles missing or malformed values without crashing, prints a regional/product/monthly revenue summary, and generates a monthly revenue bar chart using `matplotlib`.

## Features
- **Path-Independent Execution:** Uses `pathlib.Path(__file__)` so the script locates `sales_data.csv` regardless of the working directory you run it from.
- **Data Cleaning & Error Handling:** Validates dates, missing fields, and numeric conversions (`int` / `float`), logging and skipping corrupt rows cleanly.
- **Automated Chart Generation:** Exports a labeled bar chart of monthly revenue to `monthly_revenue.png`.

## How to Run

1. **Install `matplotlib`** (if not already installed):
   ```bash
   pip install matplotlib
   ```

2. **Run the script from anywhere in your repository:**
   ```bash
   python Python/sales_data/analysis.py
   ```
   *(Or from inside the folder: `python analysis.py`)*

## Sample Output

```text
=== DATA CLEANING REPORT ===
Valid rows processed : 29
Rows skipped         : 3
  - Line 25 (OrderID=1024): Missing required field(s)
  - Line 28 (OrderID=1027): Invalid value (could not convert string to float: 'N/A')
  - Line 31 (OrderID=1030): Missing required field(s)

=== SALES SUMMARY ===
Total Revenue : \$29,955.00
Total Units   : 163

=== REVENUE BY REGION ===
  Ontario   : \$14,075.00
  Quebec    : \$10,470.00
  Alberta   : \$5,410.00

=== REVENUE BY PRODUCT ===
  Laptop    : \$16,150.00
  Monitor   : \$6,960.00
  Keyboard  : \$2,625.00
  Mouse     : \$2,240.00
  Headset   : \$1,980.00

=== MONTHLY REVENUE ===
  2026-01: \$3,945.00
  2026-02: \$3,590.00
  2026-03: \$4,925.00
  2026-04: \$2,935.00
  2026-05: \$2,460.00
  2026-06: \$2,460.00
  2026-07: \$4,965.00
  2026-08: \$4,675.00

Chart saved to: .../Python/sales_data/monthly_revenue.png
```
