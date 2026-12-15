import csv

def read_orders(path):
    file = open(path, mode="r", newline="", encoding="utf-8")
    orders = list(csv.DictReader(file))
    for order in orders:
        order['amount'] = int(order['amount'])
    return orders
