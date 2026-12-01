import sqlite3
import pandas as pd

conn = sqlite3.connect("microbiome.db")

# Display all database tables
tables = pd.read_sql_query("""
SELECT name
FROM sqlite_master
WHERE type='table';
""", conn)

print("DATABASE TABLES")
print(tables)

# Display columns in each table
for table in tables["name"]:
    print("\nTABLE:", table)

    columns = pd.read_sql_query(
        f"PRAGMA table_info({table})", conn
    )

    print(columns[["name", "type"]])

    # Display first five records
    data = pd.read_sql_query(
        f"SELECT * FROM {table} LIMIT 5", conn
    )

    print(data)

conn.close()
