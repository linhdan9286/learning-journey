from datetime import date
import json
import sys


def read_file(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def store_valid_order(path: str, orders: list[dict]):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(orders, file, ensure_ascii=False, indent=2)


def validate(order: dict):
    if "order_id" not in order:
        raise ValueError("missing order_id")
    if "customer_id" not in order:
        raise ValueError("missing customer_id")
    if "amount" not in order:
        raise ValueError("missing amount")
    if "status" not in order:
        raise ValueError("missing status")
    if "created_at" not in order:
        raise ValueError("missing created_at")
    if not isinstance(order["amount"], (int, float)) or isinstance(
        order["amount"], bool
    ):
        raise ValueError("amount is not a number")
    if order["amount"] <= 0:
        raise ValueError("amount out of range")
    if order["status"] not in ("completed", "cancelled", "pending"):
        raise ValueError("status out of range")
    try:
        date.fromisoformat(order["created_at"])
    except (ValueError, TypeError):
        raise ValueError("invalid created_at")


def main():
    data_path = "week-01/data/orders_broken.json"
    try:
        orders = read_file(data_path)
    except FileNotFoundError:
        sys.exit(f"Input file not found: {data_path}")

    valid_orders = []
    log_path = "week-01/day04/errors.log"
    cleaned_orders_path = "week-01/day04/orders_clean.json"

    with open(log_path, "w", encoding="utf-8") as file_log:
        for index, order in enumerate(orders, start=1):
            try:
                validate(order)
            except ValueError as e:
                file_log.write(f"{index} | {order.get('order_id', '?')} | {e}\n")
            else:
                valid_orders.append(order)
    store_valid_order(cleaned_orders_path, valid_orders)
    valid_count = len(valid_orders)
    print(f"Valid: {valid_count}\nInvalid: {len(orders) - valid_count}")


if __name__ == "__main__":
    main()
