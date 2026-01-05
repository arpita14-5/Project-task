def detect_fraud(transactions):
    suspicious = []
    last_location = {}

    for tx in transactions:
        tx_id = tx["id"]
        amount = tx["amount"]
        location = tx["location"]

        # Rule 1: High amount
        if amount > 50000:
            suspicious.append(tx)
            continue

        # Rule 2: Location change
        if tx_id in last_location and last_location[tx_id] != location:
            suspicious.append(tx)

        last_location[tx_id] = location

    return suspicious

if __name__ == "__main__":
    # Sample transaction data
    transactions = [
        {"id": "user1", "amount": 1000, "location": "New York"},
        {"id": "user1", "amount": 2000, "location": "New York"},
        {"id": "user1", "amount": 1500, "location": "Los Angeles"},  # Suspicious: location change
        {"id": "user2", "amount": 60000, "location": "Chicago"},     # Suspicious: high amount
        {"id": "user2", "amount": 500, "location": "Chicago"},
        {"id": "user3", "amount": 3000, "location": "Miami"},
        {"id": "user3", "amount": 2500, "location": "Miami"},
        {"id": "user3", "amount": 1800, "location": "Boston"}        # Suspicious: location change
    ]
    
    suspicious_transactions = detect_fraud(transactions)
    
    print("Transaction Fraud Detection Results:")
    print(f"Total transactions: {len(transactions)}")
    print(f"Suspicious transactions: {len(suspicious_transactions)}")
    
    if suspicious_transactions:
        print("\nSuspicious Transactions:")
        for tx in suspicious_transactions:
            print(f"ID: {tx['id']}, Amount: ${tx['amount']}, Location: {tx['location']}")
    else:
        print("No suspicious transactions detected.")
