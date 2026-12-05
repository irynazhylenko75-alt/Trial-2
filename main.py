
from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics

CSV_PATH = "data/sales.csv"
REPORT_PATH = "reports/sales_report.txt"


def main():
    analytics = SalesAnalytics()

    for rows in read_sales(CSV_PATH, chunk_size=20):
        for row in rows:
            try:
                sale = Sale(row)
            except ValueError:
                continue

            analytics.add_sale(sale)

            print("Total sales:", analytics.total_sales)
            print("Completed sales:", analytics.completed_sales)
            print("Revenue:", analytics.total_revenue)


    report = analytics.build_report()

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report + "\n")

    print(report)
    print()
    print(f"Sale creation attempts: {Sale.total_attempts}")
    print(f"Successfully created: {Sale.created_orders_count}")


if __name__ == "__main__":
    main()

