print("----- Monthly Budget Tracker -----")

income = float(input("Monthly income: "))
number_of_expenses = int(input("How many expenses do you want to record? "))

expenses = []

for i in range(1, number_of_expenses + 1):
    expense = float(input(f"Expense {i}: "))
    expenses.append(expense)

print()
print(f"Monthly income: {income} EUR")
print("Expenses:", expenses)

total_expenses = sum(expenses)
print(f"Biggest expense: {max(expenses)} EUR")
print(f"Smallest expense: {min(expenses)} EUR")
print(f"Total expenses: {total_expenses} EUR")

average_expense = total_expenses / len(expenses)
print(f"Average expense: {average_expense} EUR")

remaining_money = income - total_expenses
print(f"Remaining money: {remaining_money} EUR")

spent_percentage = total_expenses / income * 100

above_average = []
for expense in expenses:
    if expense > average_expense:
        above_average.append(expense)

print(f"Spent: {spent_percentage}%")
print("Expenses above average:", above_average)

if total_expenses > income:
    print("Budget exceeded")
elif spent_percentage > 80:
    print("Warning: High expenses")
else:
    print("Budget under control")
