def calculate(value, amount) -> tuple:
    max_qty = int(amount // value)
    return (max_qty, amount - (max_qty*value))

amount = float(input("What is the change? ")[1::]) # Strip $

no_of_10_note, change = calculate(10, amount)
print(f"$10 note: {no_of_10_note}")
no_of_2_note, change = calculate(2, change)
print(f"$2 note: {no_of_2_note}")
no_of_1_coin, change= calculate(1, change)
print(f"$1 note: {no_of_1_coin}")
no_of_10_cent_coin, change = calculate(0.1, change)
print(f"10 cents coin: {no_of_10_cent_coin}")
no_of_1_cent_coin, change = calculate(0.01, change)
print(f"1 cent coin: {no_of_1_cent_coin}")