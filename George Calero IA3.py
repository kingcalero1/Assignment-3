# input user sales target
sales_target = float(input("Enter total sales target: "))
while sales_target <= 0:
    print("Invalid Input")
    sales_target = float(input("Enter total sales target: "))

cumulative_sales = 0

# Loop for 5 days
for day in range(1, 6):

    daily_sales = float(input(f"Enter day {day} sales: "))

    while daily_sales <= 0:
        print("Invalid Input")
        daily_sales = float(input(f"Enter day {day} sales: "))

    cumulative_sales += daily_sales
    percent_sales = (cumulative_sales / sales_target) * 100

    print(f"Cumulative Sales: {cumulative_sales} ({round(percent_sales, 1)}%)")