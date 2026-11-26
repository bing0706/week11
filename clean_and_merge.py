"""Clean, merge and summarise customer/order data into an SQLite database.

Run with: python clean_and_merge.py
"""

from pathlib import Path

import pandas as pd
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "database.db"

CURRENCY_RATES = {
    "USD": 6.9,
    "EUR": 7.5,
    "CNY": 1.0,
    "JPY": 0.05,
}


def load_data():
    """Read customer data and all order*.txt files from the data directory."""
    customers = pd.read_csv(DATA_DIR / "customer.txt")
    order_files = sorted(DATA_DIR.glob("order*.txt"))
    if not order_files:
        raise FileNotFoundError("No order*.txt files found in the data directory.")
    orders = pd.concat(
        [pd.read_csv(path) for path in order_files], ignore_index=True
    )
    print(f"Loaded order files: {[path.name for path in order_files]}")
    return customers, orders


def clean_data(customers, orders):
    """Remove duplicate rows from both datasets."""
    customers = customers.drop_duplicates().reset_index(drop=True)
    orders = orders.drop_duplicates().reset_index(drop=True)
    return customers, orders


def convert_to_cny(orders):
    """Add an amount_cny column using the fixed conversion rates."""
    orders = orders.copy()
    orders["rate"] = orders["currency"].map(CURRENCY_RATES)
    if orders["rate"].isna().any():
        unknown = orders.loc[orders["rate"].isna(), "currency"].unique()
        raise ValueError(f"Unknown currency code(s): {list(unknown)}")
    orders["amount_cny"] = (orders["amount"] * orders["rate"]).round(2)
    orders = orders.drop(columns=["rate"])
    return orders


def merge_data(customers, orders):
    """Join orders with customers on customer_id."""
    return pd.merge(orders, customers, on="customer_id", how="inner")


def build_summary(merged):
    """Compute average amount_cny per region."""
    summary = (
        merged.groupby("region", as_index=False)["amount_cny"]
        .mean()
        .round(2)
        .rename(columns={"amount_cny": "avg_amount_cny"})
    )
    return summary


def save_to_database(merged, summary):
    """Write both tables to the SQLite database (replace on each run)."""
    with sqlite3.connect(DB_PATH) as conn:
        merged.to_sql("merged_orders", conn, if_exists="replace", index=False)
        summary.to_sql("region_summary", conn, if_exists="replace", index=False)


def main():
    customers, orders = load_data()
    customers, orders = clean_data(customers, orders)
    orders = convert_to_cny(orders)
    merged = merge_data(customers, orders)
    summary = build_summary(merged)
    save_to_database(merged, summary)

    print(f"Database written to: {DB_PATH}")
    print("\nMerged orders:")
    print(merged.to_string(index=False))
    print("\nAverage amount_cny by region:")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
