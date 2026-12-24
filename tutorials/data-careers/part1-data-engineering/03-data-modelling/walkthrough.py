# Data Careers with Python, lesson 3: Data modelling: keys, relationships and normalisation
# All the lesson's code samples in order: each one builds on the one before.
# Learn it step by step on https://learningquiz.in

# ---- Code sample 1 ----
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE orders_flat (
    order_id INTEGER, order_date TEXT,
    customer_name TEXT, customer_email TEXT, customer_city TEXT,
    product_name TEXT, unit_price REAL, qty INTEGER)""")
db.executemany("INSERT INTO orders_flat VALUES (?, ?, ?, ?, ?, ?, ?, ?)", [
    (1, "2025-03-01", "Maya Rao",  "maya@example.com", "Pune",  "Notebook",  4.50, 2),
    (1, "2025-03-01", "Maya Rao",  "maya@example.com", "Pune",  "Pen set",   6.00, 1),
    (2, "2025-03-02", "Tom Eze",   "tom@example.com",  "Leeds", "Desk lamp", 18.00, 1),
    (3, "2025-03-04", "Maya Rao",  "maya@example.com", "Pune",  "Desk lamp", 18.00, 1),
    (4, "2025-03-05", "Tom Eze",   "tom@example.com",  "Leeds", "Notebook",  4.50, 5),
    (5, "2025-03-07", "Ines Cole", "ines@example.com", "Oslo",  "Pen set",   6.00, 3),
    (6, "2025-03-09", "Maya Rao",  "maya@example.com", "Pune",  "Notebook",  4.50, 1),
])
print(db.execute("SELECT COUNT(*) FROM orders_flat").fetchone()[0], "rows")
print(db.execute("SELECT COUNT(DISTINCT customer_email) FROM orders_flat").fetchone()[0], "customers")
print(db.execute("SELECT COUNT(*) FROM orders_flat WHERE customer_email = 'maya@example.com'").fetchone()[0],
      "copies of Maya's name, email and city")

# Maya moves to Leeds. We fix only the order we happened to be looking at.
db.execute("UPDATE orders_flat SET customer_city = 'Leeds' WHERE order_id = 3")
cities = db.execute("SELECT COUNT(DISTINCT customer_city) FROM orders_flat WHERE customer_email = 'maya@example.com'").fetchone()[0]
print(cities, "different cities for one customer")

# ---- Code sample 2 ----
# continue with the same db and orders_flat table
# Put Maya's city back first, so every copy agrees again before we split.
db.execute("UPDATE orders_flat SET customer_city = 'Pune' WHERE order_id = 3")
db.executescript("""
PRAGMA foreign_keys = ON;                                  -- SQLite checks keys only when you ask

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    city  TEXT NOT NULL);
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    unit_price REAL NOT NULL);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL,
    customer_id INTEGER NOT NULL REFERENCES customers (customer_id));
CREATE TABLE order_items (
    order_id   INTEGER NOT NULL REFERENCES orders (order_id),
    product_id INTEGER NOT NULL REFERENCES products (product_id),
    qty INTEGER NOT NULL CHECK (qty > 0),
    PRIMARY KEY (order_id, product_id));

INSERT INTO customers (name, email, city)
    SELECT DISTINCT customer_name, customer_email, customer_city FROM orders_flat ORDER BY customer_name;
INSERT INTO products (name, unit_price)
    SELECT DISTINCT product_name, unit_price FROM orders_flat ORDER BY product_name;
INSERT INTO orders (order_id, order_date, customer_id)
    SELECT DISTINCT f.order_id, f.order_date, c.customer_id
    FROM orders_flat f JOIN customers c ON c.email = f.customer_email;
INSERT INTO order_items (order_id, product_id, qty)
    SELECT f.order_id, p.product_id, f.qty
    FROM orders_flat f JOIN products p ON p.name = f.product_name;
""")
for table in ("orders_flat", "customers", "products", "orders", "order_items"):
    print(f"{table:12s}", db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0], "rows")
print(db.execute("SELECT * FROM customers").fetchall())
print(db.execute("SELECT * FROM orders").fetchall())

# ---- Code sample 3 ----
# continue with the same db
import pandas as pd

rebuilt = pd.read_sql_query("""
    SELECT o.order_id, o.order_date, c.name AS customer_name, c.email AS customer_email,
           c.city AS customer_city, p.name AS product_name, p.unit_price, i.qty
    FROM order_items i
    JOIN orders    o ON o.order_id    = i.order_id
    JOIN customers c ON c.customer_id = o.customer_id
    JOIN products  p ON p.product_id  = i.product_id
    ORDER BY o.order_id, p.name""", db)
print(rebuilt.head(4).to_string(index=False))

original = pd.read_sql_query("SELECT * FROM orders_flat ORDER BY order_id, product_name", db)
print("same rows as the messy table:", rebuilt.equals(original))

# ---- Code sample 4 ----
# continue with the same db
# 1. The parent row does not exist: customer 99 was never created.
try:
    db.execute("INSERT INTO orders (order_id, order_date, customer_id) VALUES (7, '2025-03-10', 99)")
except sqlite3.IntegrityError as err:
    print("rejected:", err)

# 2. A parent that still has children cannot be deleted.
try:
    db.execute("DELETE FROM customers WHERE email = 'tom@example.com'")
except sqlite3.IntegrityError as err:
    print("rejected:", err)

# 3. A duplicate primary key.
try:
    db.execute("INSERT INTO order_items (order_id, product_id, qty) VALUES (1, 2, 9)")
except sqlite3.IntegrityError as err:
    print("rejected:", err)

print(db.execute("SELECT COUNT(*) FROM orders").fetchone()[0], "orders, unchanged")

# ---- Code sample 5 ----
# continue with the same db
db.commit()                                  # the failed inserts above left a transaction open, and SQLite ignores PRAGMA foreign_keys inside one
db.execute("PRAGMA foreign_keys = OFF")     # what a brand-new SQLite connection does by default
db.execute("INSERT INTO orders (order_id, order_date, customer_id) VALUES (7, '2025-03-10', 99)")
print("accepted with checks off")
orphans = db.execute("""SELECT o.order_id, o.customer_id
                        FROM orders o LEFT JOIN customers c ON c.customer_id = o.customer_id
                        WHERE c.customer_id IS NULL""").fetchall()
print("orphans found by a LEFT JOIN:", orphans)

# ---- Code sample 6 ----
from sqlalchemy import create_engine, event, text
from sqlalchemy.exc import IntegrityError

engine = create_engine("sqlite:///:memory:")

@event.listens_for(engine, "connect")           # runs for every new connection the pool opens
def switch_on_foreign_keys(dbapi_connection, record):
    dbapi_connection.execute("PRAGMA foreign_keys = ON")

with engine.begin() as conn:
    conn.execute(text("CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, name TEXT NOT NULL)"))
    conn.execute(text("""CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL REFERENCES customers (customer_id))"""))
    conn.execute(text("INSERT INTO customers VALUES (1, 'Maya Rao')"))
    conn.execute(text("INSERT INTO orders VALUES (10, 1)"))          # fine: customer 1 exists

try:
    with engine.begin() as conn:                                      # rolls back if anything raises
        conn.execute(text("INSERT INTO orders VALUES (11, 42)"))       # customer 42 does not exist
except IntegrityError as err:
    print(type(err).__name__)
    print(err.orig)                                                   # the message from SQLite itself

with engine.connect() as conn:
    print(conn.execute(text("SELECT COUNT(*) FROM orders")).scalar(), "order stored")

# ---- Code sample 7 ----
# continue with the same db
db.execute("""CREATE TABLE sales_wide AS
    SELECT o.order_id, o.order_date, c.name AS customer, c.city, p.name AS product,
           i.qty, i.qty * p.unit_price AS amount
    FROM order_items i
    JOIN orders o ON o.order_id = i.order_id
    JOIN customers c ON c.customer_id = o.customer_id
    JOIN products p ON p.product_id = i.product_id""")

# the analyst's question needs no joins at all
q = "SELECT city, SUM(amount) FROM sales_wide GROUP BY city ORDER BY city"
print(db.execute(q).fetchall())

# Maya moves. One UPDATE in the clean table...
db.execute("UPDATE customers SET city = 'Leeds' WHERE email = 'maya@example.com'")
print("wide table still says:", db.execute(q).fetchall())

# ...so the wide table is rebuilt from the clean ones, never edited by hand
db.execute("DROP TABLE sales_wide")
db.execute("""CREATE TABLE sales_wide AS
    SELECT o.order_id, o.order_date, c.name AS customer, c.city, p.name AS product,
           i.qty, i.qty * p.unit_price AS amount
    FROM order_items i
    JOIN orders o ON o.order_id = i.order_id
    JOIN customers c ON c.customer_id = o.customer_id
    JOIN products p ON p.product_id = i.product_id""")
print("after the rebuild:   ", db.execute(q).fetchall())
