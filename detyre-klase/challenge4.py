cart = []
choice = ""
print("-----This is you digital shopping cart-----")
print("Below are the actions that you can do.")
print("1 - To add product")
print("2 - To remove product")
print("3 - To search product")
print("4 - To show all products")
print("5 - To show total number of products")
print("6 - To sort products A-Z")
print("7 - To exit")

while choice != 7:
    choice = int(input("Give your next action: "))

    if choice == 1:
        product = input("Product name: ")
        if product == "":
            print("Product name cannot be empty")
        elif product in cart:
            print(f"{product} is already in the cart")
        else:
            cart.append(product)
            print(f"{product} was added to the cart")

    elif choice == 2:
        product = input("Product to remove: ")
        if product in cart:
            cart.remove(product)
            print(f"{product} was removed from the cart")
        else:
            print(f"{product} is not in the cart.")

    elif choice == 3:
        product = input("Product to search: ")
        if product in cart:
            print(
                f"The {product} product is in the cart at position {cart.index(product) + 1}."
            )
        else:
            print(f"The {product} product isn't in the cart.")

    elif choice == 4:
        if len(cart) == 0:
            print("The cart is empty")
        else:
            print("Products in the cart:")
            number = 1
            for product in cart:
                print(f"{number}. {product}")
                number += 1

    elif choice == 5:
        print(f"There are {len(cart)} total products in the cart")

    elif choice == 6:
        cart.sort()
        print("Products sorted a-z:", cart)

    elif choice == 7:
        print("Goodbye!")

    else:
        print("Invalid option. Please choose 1-7.")
