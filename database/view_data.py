import sqlite3

# Connect to database
connection = sqlite3.connect("database/bank_transactions.db")

cursor = connection.cursor()

# Retrieve all transactions
cursor.execute("SELECT * FROM transactions")

records = cursor.fetchall()

print("ALL BANK TRANSACTIONS")
print("---------------------")

for row in records:
    print(row)

connection.close()