print("----- Transaction Data Processing System -----")

balance = 500

transactions = [200, -100, 350, -50, 0, -1200, 400, -200, 150, -300, 0, 500]
successful_transactions = []
rejected_transactions = []
total_deposit = 0
total_withdraw = 0
balance_history = []

print("Your first inital balance", balance)

i = 1
for transaction in transactions:
    if transaction == 0:
        print("Transactions with the sum of 0 are denied.")
        rejected_transactions.append(transaction)
        i += 1
        continue

    if transaction > 0:
        balance += transaction
        total_deposit += transaction
        successful_transactions.append(transaction)
        print(f"You deposit {transaction} EUR from the balance")
        print(f"After {i} transaction the balance is: {balance}")
    elif transaction < 0:
        if balance + transaction < 0:
            print("Transaction denied, you don't have engouh resources")
            rejected_transactions.append(transaction)
            i += 1
            continue
        balance += transaction
        total_withdraw -= transaction
        successful_transactions.append(transaction)
        print(f"You withdraw {transaction} EUR from the balance")
        print(f"After {i} transaction the balance is: {balance}")

    balance_history.append(balance)
    i += 1

print("Finale balance is:", balance)
print("Successfull transactions:", successful_transactions)
print("Rejected transactions:", rejected_transactions)
print("The biggest deposit make is", max(successful_transactions))
print("The biggest withdraw make is", min(successful_transactions))
print(
    f"There were {len(successful_transactions) / len(transactions) * 100}% of successfull transactions"
)
print("Total deposit", total_deposit)
print("Total withdraw", total_withdraw)

print("The biggest balance is", max(balance_history))
print("The smallest balance is", min(balance_history))
