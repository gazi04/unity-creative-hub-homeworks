print("----- Restaurant Order System -----")
print()

menu = {"Pizza": 5.0, "Burger": 3.5, "Pasta": 4.0, "Salad": 2.5, "Water": 1.0}


def print_menu(menu):
    for item, value in menu.items():
        print(f"{item} - {value} EUR")


print("This is our menu:")
print_menu(menu)

user_input = ""
orders = []
quantity_of_orders = []
total_price = 0

while user_input != "finish":
    order_item = input("What do you want to order (or 'finish'): ")

    if order_item == "finish":
        print("Order finished")
        break

    if order_item not in menu:
        print(
            f"The {order_item} isn't on our menu. Please choose something from our menu."
        )
        print("This is our menu:")
        print_menu(menu)
        continue

    quantity = int(input(f"How many {order_item} do you want: "))

    if 0 >= quantity:
        print(f"You can't order {order_item} with a quantity of {quantity}")
        continue

    total_price += menu[order_item] * quantity
    orders.append(order_item)
    quantity_of_orders.append(quantity)


print("----- Your bill -----")
for i in range(len(orders)):
    order, quantity = orders[i], quantity_of_orders[i]
    price = menu[order] * quantity
    print(f"- {order}\t{menu[order]}x{quantity}: {price} EUR")


if total_price > 25:
    discount = total_price * 0.1
else:
    discount = 0

final_total = total_price - discount
print()
print(f"Initial Total: {total_price:.2f} EUR")
print(f"Discount: {discount:.2f} EUR")
print(f"Final Total: {final_total:.2f} EUR")
