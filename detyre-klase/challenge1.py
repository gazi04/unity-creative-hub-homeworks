print("----- Cinema ticker system -----")
print()

name = input("Customer name: ")
age = int(input("Age: "))
is_student = input("Are you a student? yes/no: ")
tickets = int(input("Number of tickets: "))

if age < 12:
    price = 3
elif age <= 17:
    price = 5
else:
    price = 8

if is_student == "yes":
    discount = price * 20 / 100
else:
    discount = 0

final_price = price - discount
total = final_price * tickets

print(f"Customer: {name}")
print(f"Ticket price: {price:.2f} EUR")
print(f"Discount: {discount:.2f} EUR")
print(f"Final price: {final_price:.2f} EUR")
print(f"Tickets: {tickets}")
print(f"Total price: {total:.2f} EUR")
print("-------------------------")
