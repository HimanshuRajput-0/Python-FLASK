import sqlite3
import os

# Connect to database
db_path = os.path.join(os.path.dirname(__file__), 'database.db')

conn = sqlite3.connect(db_path)

# Check tables
tables = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""").fetchall()

print("Available tables:", tables)

# Check customer records
if ('customers',) in tables:

    records = conn.execute(
        "SELECT * FROM customers"
    ).fetchall()

    print("\nCustomer Records:")

    for record in records:
        print(record)

else:
    print("Customers table does not exist!")

conn.close()

