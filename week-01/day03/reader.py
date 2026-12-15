import csv

def read_orders(path: str) -> list[dict]:
    with open(path, mode="r", newline="", encoding="utf-8") as file:
        orders = list(csv.DictReader(file))
        for order in orders:
            order['amount'] = int(order['amount'])
        return orders
