from reader import read_orders
from filters import filter_orders, total_by_customer, summary


if __name__ == "__main__":
    all_orders = read_orders("week-01/data/orders.csv")
    big_orders = filter_orders(all_orders, 1000000)
    print(summary(big_orders))
    print("=============")
    customer_ranking = sorted(total_by_customer(big_orders).items(), key=lambda item: item[1], reverse=True)
    print(f"Customers by total: {customer_ranking}")
    print("=============")
    print(summary(filter_orders(all_orders, 0, "cancelled")))
    print("=============")
    print(customer_ranking[:3])
