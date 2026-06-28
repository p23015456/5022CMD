# transaction.py - Entity class representing a customer transaction

class Transaction:
    """
    Entity class representing a customer transaction in an online shopping system.
    Each Transaction object is stored in a 1D list and sorted/searched by transactionID.
    """

    def __init__(self, transaction_id, customer_name, product_name, amount, transaction_date):
        self.transaction_id   = transaction_id    # str   – unique ID e.g. "TXN001"
        self.customer_name    = customer_name     # str   – full name of the customer
        self.product_name     = product_name      # str   – name of purchased product
        self.amount           = amount            # float – purchase amount in RM
        self.transaction_date = transaction_date  # str   – date string "YYYY-MM-DD"

    def __str__(self):
        return (f"  ID       : {self.transaction_id}\n"
                f"  Customer : {self.customer_name}\n"
                f"  Product  : {self.product_name}\n"
                f"  Amount   : RM {self.amount:.2f}\n"
                f"  Date     : {self.transaction_date}")

    def __repr__(self):
        return f"Transaction({self.transaction_id})"