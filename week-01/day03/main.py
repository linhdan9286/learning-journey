from reader import read_orders
from filters import filter_orders, total_by_customer, summary


if __name__ == "__main__":
    print(summary(filter_orders(read_orders("week-01/data/orders.csv"), 1000000)))
    print(total_by_customer(filter_orders(read_orders("week-01/data/orders.csv"), 1000000)))
    print(summary(filter_orders(read_orders("week-01/data/orders.csv"), 0, "cancelled")))