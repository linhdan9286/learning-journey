def filter_orders(orders: list[dict], min_amount: int, status="completed") -> list[dict]:
    # output = []
    # for order in orders:
    #     if order['status'] == status and order['amount'] >= min_amount:
    #         output.append(order)
    # return output
    return [order for order in orders if order['status'] == status and order['amount'] >= min_amount]

def total_by_customer(orders: list[dict]) -> list[dict[str, int]]:
    output = {}
    for order in orders:
        output[order['customer_name']] = output.get(order['customer_name'], 0) + order['amount']
    return sorted(output.items(), key=lambda item: item[1], reverse=True)

def summary(orders: list[dict]) -> list[int, int]:
    total_amount = 0
    for order in orders:
        total_amount += order['amount']

    return [len(orders), total_amount]
