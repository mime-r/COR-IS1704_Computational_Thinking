month_number = int(input("Enter month: "))
month_days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

if 1 <= month_number <= 12:
    print(f"There are {month_days[month_number + 1]} days in this month.")
else:
    print("Enter a number between 1 and 12 only!")