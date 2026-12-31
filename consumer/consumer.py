import json
import sqlite3

# Read transactions
with open("transactions.json", "r") as file:
    transactions = json.load(file)

# Connect to database
connection = sqlite3.connect("database/bank_transactions.db")
cursor = connection.cursor()

normal_count = 0
suspicious_count = 0

print("BANK TRANSACTION PROCESSING")
print("----------------------------")

for transaction in transactions:

    amount = transaction["amount"]

    # Fraud detection
    if amount > 50000:
        status = "SUSPICIOUS"
        suspicious_count += 1
    else:
        status = "NORMAL"
        normal_count += 1

    # Insert transaction into database
    cursor.execute("""
        INSERT OR REPLACE INTO transactions
        (transaction_id, account_id, amount,
         transaction_type, timestamp, status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        transaction["transaction_id"],
        transaction["account_id"],
        amount,
        transaction["transaction_type"],
        transaction["timestamp"],
        status
    ))

    print("Transaction:", transaction["transaction_id"],
          "| Status:", status)

# Save database changes
connection.commit()
connection.close()

print("\nDATABASE INSERTION COMPLETED")
print("Total Transactions:", len(transactions))
print("Normal Transactions:", normal_count)
print("Suspicious Transactions:", suspicious_count)