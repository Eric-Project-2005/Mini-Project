import random
import time
import json
from datetime import datetime

transactions = []

print("BANK TRANSACTION PRODUCER STARTED")
print("----------------------------------")

for i in range(1, 6):

    transaction = {
        "transaction_id": random.randint(1000, 9999),
        "account_id": random.randint(100, 500),
        "amount": random.randint(100, 100000),
        "transaction_type": random.choice(
            ["UPI", "ATM", "Bank Transfer"]
        ),
        "timestamp": str(datetime.now())
    }

    transactions.append(transaction)

    print("\nTransaction Number:", i)
    print(transaction)

    time.sleep(2)

with open("transactions.json", "w") as file:
    json.dump(transactions, file, indent=4)

print("\nAll transactions saved successfully!")