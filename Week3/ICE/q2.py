def get_day_of_week(n: int) -> str:
    days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
    return days[n-1]

n_of_week = int(input("Enter a number indicating the day of the week [0 to 6]: "))

if n_of_week < 0:
    print("Your number should be at least 0.")
elif n_of_week > 6:
    print("Your number should be at most 6.")
else:
    print(get_day_of_week(n_of_week))