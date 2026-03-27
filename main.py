import pandas as pd
import sqlite3
import os

os.makedirs("output", exist_ok=True)

conn = sqlite3.connect("sales.db")

# JOIN customers + sales
query = """
SELECT c.name, s.product, s.price, s.date
FROM sales s
JOIN customers c
ON s.customer_id = c.id
"""

df = pd.read_sql(query, conn)
# Clean date
df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")

# Total spent per customer
customer_total = df.groupby("name")["price"].sum().reset_index()

print("\nCustomer Spending:")
print(customer_total)

# Top customer
top_customer = customer_total.sort_values(by="price", ascending=False).iloc[0]
print("\nTop Customer:", top_customer["name"])

# Save report
customer_total.to_csv("output/customer_report.csv", index=False)
conn.close()

print(df)