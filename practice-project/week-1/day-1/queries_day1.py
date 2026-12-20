import sqlite3
import pandas as pd

# Create an in-memory sales database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create sales table
cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
""")
# Insert sample sales data
cursor.executemany("""
INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?)
""", [
    (1, "Laptop", "North", 85000, "2026-01-15", 2, 0.05),
    (2, "Phone", "South", 45000, "2026-02-20", 5, 0.10),
    (3, "Tablet", "East", 32000, "2026-01-28", 3, 0.00),
    (4, "Laptop", "West", 85000, "2026-03-10", 1, 0.15),
    (5, "Phone", "North", 45000, "2026-02-05", 4, 0.05),
    (6, "Headphones", "South", 8000, "2026-03-15", 10, 0.00),
    (7, "Tablet", "North", 32000, "2026-04-01", 2, 0.08),
    (8, "Laptop", "East", 85000, "2026-01-20", 3, 0.10),
    (9, "Phone", "West", 45000, "2026-04-18", 6, 0.00),
    (10, "Headphones", "East", 8000, "2026-02-28", 8, 0.05),
    (11, "Tablet", "South", 32000, "2026-03-22", 1, 0.12),
    (12, "Laptop", "South", 85000, "2026-05-10", 2, None)
])

conn.commit()
# Display all sales records
result = pd.read_sql("SELECT * FROM sales", conn)
print(result)

# Check total number of records
print("Total records:", len(result))

# Query 1: Display only Laptop sales
result = pd.read_sql(
    "SELECT * FROM sales WHERE product = 'Laptop'",
    conn
)

print("\nLaptop Sales:")
print(result)
# Query 2: Laptop sales in the North region
result = pd.read_sql(
    "SELECT * FROM sales WHERE product = 'Laptop' AND region = 'North'",
    conn
)

print("\nLaptop Sales in North:")
print(result)
# Query 3: Sales from North or South region
result = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North' OR region = 'South'",
    conn
)

print("\nSales from North or South:")
print(result)
# Query 4: Sales excluding the East region
result = pd.read_sql(
    "SELECT * FROM sales WHERE NOT region = 'East'",
    conn
)

print("\nSales excluding East:")
print(result)
# Query 5: Find products whose names start with 'Lap'
result = pd.read_sql(
    "SELECT * FROM sales WHERE product LIKE 'Lap%'",
    conn
)

print("\nProducts starting with Lap:")
print(result)
# Query 6: Sales from North or West
result = pd.read_sql(
    "SELECT * FROM sales WHERE region IN ('North', 'West')",
    conn
)

print("\nSales from North or West:")
print(result)
# Query 7: Sales with amount between 30000 and 50000
result = pd.read_sql(
    "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000",
    conn
)

print("\nSales between 30000 and 50000:")
print(result)
# Query 8: Find sales with missing discount
result = pd.read_sql(
    "SELECT * FROM sales WHERE discount IS NULL",
    conn
)

print("\nSales with missing discount:")
print(result)
# Query 9: Sales with amount greater than 50000
result = pd.read_sql(
    "SELECT * FROM sales WHERE amount > 50000",
    conn
)

print("\nSales above 50000:")
print(result)
# Query 10: Sales with quantity less than or equal to 2
result = pd.read_sql(
    "SELECT * FROM sales WHERE quantity <= 2",
    conn
)

print("\nSales with quantity <= 2:")
print(result)
# Export North region sales to CSV
north_sales = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'",
    conn
)

north_sales.to_csv(
    "practice-project/week-1/day-1/north_sales.csv",
    index=False
)

print("\nNorth region sales exported successfully!")