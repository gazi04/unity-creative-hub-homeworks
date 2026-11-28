sales = [250, -20, 450, 0, 120, 800, -50, 300, 150, 0, 600, 90, 1000, -10]

record_length = len(sales)

valid_sales = []
invalid_sales = []
sales_above_500 = 0
sales_with_10_percent_off = []
for s in sales:
    if s > 0:
        valid_sales.append(s)
        sales_with_10_percent_off.append(s - (s * 0.1))

        if s > 500:
            sales_above_500 += 1
    else:
        valid_sales.append(s)

total_sales = 0
for s in valid_sales:
    total_sales += s

aveg_total_sales = total_sales / len(valid_sales)
biggest_sale = max(valid_sales)
smallest_sale = min(valid_sales)

percentage_of_valid_records = len(valid_sales) / len(sales) * 100

print("Number of valid sales", len(valid_sales))
print("Number of invalid sales", len(invalid_sales))
print(f"There are {sales_above_500} sales above 500 EUR")
print("Total of sales", total_sales)
print("Average of sales is", aveg_total_sales)
print("Biggest sale", biggest_sale)
print("Lowest sale", smallest_sale)
print(f"There are {percentage_of_valid_records}% of valid sale records")

print("Data Quality| Status")
if percentage_of_valid_records < 50:
    print("50%| Poor")
elif percentage_of_valid_records < 70:
    print("50% - 70%| Needs Improvement")
elif percentage_of_valid_records < 90:
    print("70% - 90%| Good")
else:
    print("90% – 100%| Excellent")
