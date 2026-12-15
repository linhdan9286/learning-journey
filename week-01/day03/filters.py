def filter_orders(orders: list[dict], min_amount: int, status="completed") -> list[dict]:
    return [order for order in orders 
            if order['status'] == status and order['amount'] > min_amount]

def total_by_customer(orders: list[dict]) -> dict[str, int]:
    output = {}
    for order in orders:
        output[order['customer_name']] = output.get(order['customer_name'], 0) + order['amount']
    return output

def summary(orders: list[dict]) -> tuple[int, int]:
    return [len(orders), sum(order['amount'] for order in orders)]
