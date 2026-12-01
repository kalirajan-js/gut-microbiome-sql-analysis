
import sqlite3

# Connect to SQLite
connection = sqlite3.connect("microbiome.db")

# Enable foreign keys
connection.execute("PRAGMA foreign_keys = ON")

# Read SQL schema
with open("schema.sql", "r") as file:
    schema = file.read()

# Create tables
connection.executescript(schema)

# Save changes
connection.commit()

# Check created tables
tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print("Created tables:")
for table in tables:
    print(table[0])

connection.close()

