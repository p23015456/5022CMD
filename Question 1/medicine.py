class Medicine:
    def __init__(self, medicine_id, name, category, price, quantity):
        self.medicine_id = medicine_id  # str: unique identifier, used as hash key
        self.name = name                # str: product name
        self.category = category        # str: "tablet", "syrup", "supplement"
        self.price = price              # float - price in RM
        self.quantity = quantity        # int - stock count

    def __str__(self):
        return (f"[{self.medicine_id}] {self.name} | "
                f"Category: {self.category} | "
                f"Price: RM{self.price:.2f} | "
                f"Quantity: {self.quantity}")
