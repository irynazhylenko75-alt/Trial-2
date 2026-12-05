class Sale:
    VALID_STATUSES = {"completed", "cancelled", "pending"}
    REQUIERED_FIELDS = ["id", "product", "category", "quantity", "price", "status"]

    total_attempts = 0
    created_orders_count = 0

    def __init__(self, row):
        Sale.total_attempts = Sale.total_attempts + 1

        for field in self.REQUIERED_FIELDS:
            value = row.get(field)
            if value is None or str(value).strip() == "":
                raise ValueError(f"Required field {field} is missing")


        try:
            quantity = int(row["quantity"])
        except(ValueError, TypeError):
            raise ValueError("Quantity must be an integer")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        try:
            price = float(row["price"])
        except(ValueError, TypeError):
            raise ValueError("Price must be a number")
        if price <= 0:
            raise ValueError("Price must be positive")

        status = row["status"].strip()
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid status: {status}")

        self.id = row["id"].strip()
        self.product = row["product"].strip()
        self.category = row["category"].strip()
        self.quantity = quantity
        self.price = price
        self.status = status

        Sale.created_orders_count = Sale.created_orders_count + 1

    @property
    def revenue(self):
        return self.quantity * self.price
