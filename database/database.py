import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("database/bank_transactions.db")

cursor = connection.cursor()

# Create transactions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY,
    account_id INTEGER,
    amount REAL,
    transaction_type TEXT,
    timestamp TEXT,
    status TEXT
)
""")

connection.commit()

print("Database connected successfully!")
print("Transactions table created successfully!")

connection.close()