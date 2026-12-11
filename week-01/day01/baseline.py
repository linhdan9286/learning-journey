import pandas as pd
import sqlite3

df = pd.read_csv('week-01/data/orders.csv')

db = sqlite3.connect("week-01/day01/orders.db")
cur = db.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS high_value_orders (order_id TEXT, customer_id TEXT,  customer_name TEXT, amount INTEGER, status TEXT, created_at DATE)")
cur.execute("DELETE FROM high_value_orders")
for i in range(df.order_id.count()):
    order = df.loc[i]
    if order.status == "completed" and order.amount > 1000000:
        order_id = order.order_id
        customer_id = order.customer_id
        customer_name = order.customer_name
        amount = int(order.amount)
        status = order.status
        created_at = order.created_at
        query = "INSERT INTO high_value_orders VALUES (?, ?, ?, ?, ?, ?)"
        cur.execute(query, (order_id, customer_id, customer_name, amount, status, created_at))
db.commit()

cur.execute("SELECT * FROM high_value_orders")
print(cur.fetchall())
cur.execute("SELECT COUNT(*) FROM high_value_orders")
print(cur.fetchall())
cur.execute("SELECT SUM(amount) FROM high_value_orders")
print(cur.fetchall())

db.close()
