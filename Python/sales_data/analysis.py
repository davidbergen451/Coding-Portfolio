import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


def load_and_clean_sales(csv_path: Path):
    """Load sales records, skipping and reporting rows with missing or invalid values."""
    valid_rows = []
    skipped_rows = []

    if not csv_path.exists():
        raise FileNotFoundError(f"Could not find CSV file at: {csv_path}")

    with csv_path.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for line_num, row in enumerate(reader, start=2):
            order_id = (row.get("OrderID") or "").strip()
            date_str = (row.get("Date") or "").strip()
            product = (row.get("Product") or "").strip()
            region = (row.get("Region") or "").strip()
            qty_str = (row.get("Quantity") or "").strip()
            price_str = (row.get("UnitPrice") or "").strip()

            # Check for missing fields
            if not all([order_id, date_str, product, region, qty_str, price_str]):
                skipped_rows.append((line_num, row, "Missing required field(s)"))
                continue

            # Validate date format and numeric fields
            try:
                parsed_date = datetime.strptime(date_str, "%Y-%m-%d")
                quantity = int(qty_str)
                unit_price = float(price_str)

                if quantity <= 0 or unit_price < 0:
                    raise ValueError("Quantity must be > 0 and UnitPrice >= 0")

                valid_rows.append({
                    "OrderID": order_id,
                    "Date": parsed_date,
                    "Month": parsed_date.strftime("%Y-%m"),
                    "Product": product,
                    "Region": region,
                    "Quantity": quantity,
                    "UnitPrice": unit_price,
                    "Revenue": quantity * unit_price,
                })
            except ValueError as err:
                skipped_rows.append((line_num, row, f"Invalid value ({err})"))

    return valid_rows, skipped_rows


def plot_monthly_revenue(monthly_revenue: dict, output_path: Path):
    """Generate and save a bar chart of monthly revenue using matplotlib."""
    if not HAS_MATPLOTLIB:
        print("\n[Note] matplotlib is not installed. Run 'pip install matplotlib' to generate the chart.")
        return

    months = sorted(monthly_revenue.keys())
    revenues = [monthly_revenue[m] for m in months]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(months, revenues, color="#2b6cb0", width=0.55)

    ax.set_title("Monthly Sales Revenue (2026)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Month", fontsize=11)
    ax.set_ylabel("Revenue ($)", fontsize=11)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)

    # Add value labels above each bar
    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"${height:,.0f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Chart saved to: {output_path}")


def main():
    base_dir = Path(__file__).resolve().parent
    csv_path = base_dir / "sales_data.csv"
    chart_path = base_dir / "monthly_revenue.png"

    valid_rows, skipped_rows = load_and_clean_sales(csv_path)

    print("=== DATA CLEANING REPORT ===")
    print(f"Valid rows processed : {len(valid_rows)}")
    print(f"Rows skipped         : {len(skipped_rows)}")
    for line_num, raw_row, reason in skipped_rows:
        print(f"  - Line {line_num} (OrderID={raw_row.get('OrderID', 'N/A')}): {reason}")

    if not valid_rows:
        print("No valid rows available to analyze.")
        return

    total_revenue = sum(r["Revenue"] for r in valid_rows)
    total_units = sum(r["Quantity"] for r in valid_rows)

    revenue_by_region = defaultdict(float)
    revenue_by_product = defaultdict(float)
    monthly_revenue = defaultdict(float)

    for r in valid_rows:
        revenue_by_region[r["Region"]] += r["Revenue"]
        revenue_by_product[r["Product"]] += r["Revenue"]
        monthly_revenue[r["Month"]] += r["Revenue"]

    print("\n=== SALES SUMMARY ===")
    print(f"Total Revenue : ${total_revenue:,.2f}")
    print(f"Total Units   : {total_units}")

    print("\n=== REVENUE BY REGION ===")
    for region, rev in sorted(revenue_by_region.items(), key=lambda x: x[1], reverse=True):
        print(f"  {region:<10}: ${rev:,.2f}")

    print("\n=== REVENUE BY PRODUCT ===")
    for product, rev in sorted(revenue_by_product.items(), key=lambda x: x[1], reverse=True):
        print(f"  {product:<10}: ${rev:,.2f}")

    print("\n=== MONTHLY REVENUE ===")
    for month in sorted(monthly_revenue.keys()):
        print(f"  {month}: ${monthly_revenue[month]:,.2f}")

    print()
    plot_monthly_revenue(monthly_revenue, chart_path)


if __name__ == "__main__":
    main()
