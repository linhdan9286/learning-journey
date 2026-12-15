from reader import read_orders
from filters import filter_orders, total_by_customer, summary


if __name__ == "__main__":
    big_order = filter_orders(read_orders("week-01/data/orders.csv"), 1000000)
    print(summary(big_order))
    print(total_by_customer(big_order))
    
    print(summary(filter_orders(read_orders("week-01/data/orders.csv"), 0, "cancelled")))