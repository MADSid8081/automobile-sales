import sqlite3

conn = sqlite3.connect("sales.db")

# Create customers table
conn.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

# Create sales table
conn.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    price INTEGER,
    date TEXT
)
""")

# Insert data
customers = [
    (1, "Sid"),
    (2, "Rahul"),
    (3, "Aman")
]

sales = [
    (1, "Laptop", 50000, "13/03/2023"),
    (2, "Phone", 20000, "15/03/2023"),
    (1, "Tablet", 15000, "20/04/2023"),
    (3, "Laptop", 55000, "25/04/2023")
]

conn.executemany("INSERT INTO customers VALUES (?, ?)", customers)
conn.executemany("INSERT INTO sales (customer_id, product, price, date) VALUES (?, ?, ?, ?)", sales)

conn.commit()
conn.close()

print("✅ Tables created")