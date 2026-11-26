"""Flask frontend for the data pipeline SQLite database.

Run with: python app.py
Then open: http://127.0.0.1:5000
"""

import sqlite3
from pathlib import Path

from flask import Flask, jsonify, render_template

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database.db"

app = Flask(__name__)


def query_table(table_name):
    """Read all rows from a table, returning a list of dictionaries."""
    if not DB_PATH.exists():
        return []
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(f"SELECT * FROM {table_name}").fetchall()
    return [dict(row) for row in rows]


@app.route("/")
def index():
    """Main page: merged orders table and region summary table."""
    orders = query_table("merged_orders")
    summary = query_table("region_summary")
    return render_template("index.html", orders=orders, summary=summary)


@app.route("/api/data")
def api_data():
    """JSON endpoint polled by the frontend for automatic updates."""
    return jsonify(
        {
            "orders": query_table("merged_orders"),
            "summary": query_table("region_summary"),
        }
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
