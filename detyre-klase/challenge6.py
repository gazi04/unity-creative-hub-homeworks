stock = [25, 0, 8, 50, 3, 0, 120, 15, 2, 45]

number_of_products = len(stock)
total_number_of_products = 0
products_with_no_stock = []
products_with_low_stock = []
products_with_high_stock = []
for s in stock:
    total_number_of_products += s

    if s == 0:
        products_with_no_stock.append(s)

    if s > 0 and s < 10:
        products_with_low_stock.append(s)
    elif s > 10:
        products_with_high_stock.append(s)

biggest_stock = max(stock)
percentange_of_no_stocks = len(products_with_no_stock) / len(stock) * 100
percentange_of_no_and_low_stocks = (
    len(products_with_no_stock) + len(products_with_low_stock) / len(stock) * 100
)

print("Number of products", number_of_products)
print("Number of total products", total_number_of_products)
print("This is the biggest stock", biggest_stock)
print(f"There are {len(products_with_no_stock)} products with no stock")
print(f"There are {len(products_with_low_stock)} products with low stock")
print(f"There are {len(products_with_high_stock)} products with high stock")
print(f"There is {percentange_of_no_stocks}% of products with no stock")

if percentange_of_no_and_low_stocks > 30:
    print("Warning: Restock required")
