class SalesAnalytics:
    def __init__(self):
        self.total_sales = 0
        self.completed_sales = 0
        self.total_revenue = 0.0
        self.product_quantity = {}
        self.product_revenue = {}
        self.category_revenue = {}

    def add_sale(self, sale):
        self.total_sales += 1

        if sale.status != "completed":
            return

        self.completed_sales += 1
        self.total_revenue += sale.revenue

        self.product_quantity[sale.product] = (
                self.product_quantity.get(sale.product, 0) + sale.quantity
        )

        self.product_revenue[sale.product] = (
                self.product_revenue.get(sale.product, 0) + sale.revenue
        )

        self.category_revenue[sale.category] = (
                self.category_revenue.get(sale.category, 0) + sale.revenue
        )

    @property
    def average_check(self):
        if self.completed_sales == 0:
            return 0
        return self.total_revenue / self.completed_sales

    @property
    def most_popular_product(self):
        if not self.product_quantity:
            return "N/A"
        return max(self.product_quantity, key=self.product_quantity.get)

    @property
    def top_category(self):
        if not self.category_revenue:
            return "N/A"
        return max(self.category_revenue, key=self.category_revenue.get)

    def top_products(self, n=5):
        ranked = sorted(
            self.product_revenue.items(),
            key=lambda item: item[1],
            reverse=True,
        )
        return ranked[:n]

    def build_report(self):
        lines = [
            "========== SALES ANALYTICS ==========",
            f"Total sales: {self.total_sales}",
            f"Total revenue: {self.total_revenue:.2f}",
            f"Average check: {self.average_check:.2f}",
            "",
            f"Most popular product: {self.most_popular_product}",
            f"Highest revenue category: {self.top_category}",
            "",
            "Top 5 products:",
        ]
        for place, (product, revenue) in enumerate(self.top_products(), start=1):
            lines.append(f"{place}. {product} - {revenue:.2f}")
        return "\n".join(lines)

