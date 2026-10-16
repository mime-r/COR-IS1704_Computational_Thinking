
### Q3: Voucher

balance = 100.0

spending = float(input("Please pick a book. How much is in it (in $)? "))
balance -= spending

while balance > 0:
    print(f"You still have ${balance} left.")
    spending = float(input("Please pick another book. How much is in it (in $)? "))
    balance -= spending

print(f"You are done!\nThe total price is ${round(abs(balance) + 100, 2)}")