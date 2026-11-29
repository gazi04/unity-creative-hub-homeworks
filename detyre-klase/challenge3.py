balance = 1000
print("-----------This is your ATM-----------")
print(
    "1 is Check Balance\n2 is to Deposit Money\n3 is to Withdraw Money\n4 is to exit\n"
)
choice = int(input())
succesfull_commands = 0

while choice != 4:
    if choice == 1:
        print(f"Your current balance is {balance}")
    elif choice == 2:
        deposit_sum = float(input("How much do you want to deposit: "))
        if deposit_sum <= 0:
            print("You can't deposit negative or zero values")
            continue
        balance += deposit_sum
        print(f"Your current balance is now {balance}")
    elif choice == 3:
        withdraw_sum = float(input("How much do you want to withdraw: "))
        if 0 > withdraw_sum or withdraw_sum < balance:
            print("You can't withdraw negative numbers or less than your balance")
            continue

    choice = int(input("Your next action: "))
    succesfull_commands += 1

print(f"There were {succesfull_commands} successfull commands")
