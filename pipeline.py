import pandas as pd
import sqlite3
import os
import logging

# Setup logging
logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Pipeline started")

try:
    os.makedirs("output", exist_ok=True)

    # Connect DB
    conn = sqlite3.connect("sales.db")

    query = """
    SELECT c.name, s.product, s.price, s.date
    FROM sales s
    JOIN customers c
    ON s.customer_id = c.id
    """

    df = pd.read_sql(query, conn)
    conn.close()

    logging.info("Data loaded successfully")

    # Data cleaning
    df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
    df.dropna(inplace=True)

    # Transform
    customer_total = df.groupby("name")["price"].sum().reset_index()

    # Save output
    customer_total.to_csv("output/customer_report.csv", index=False)

    logging.info("Report generated successfully")

except Exception as e:
    logging.error(f"Error occurred: {e}")

logging.info("Pipeline finished")