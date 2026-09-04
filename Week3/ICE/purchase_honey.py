from retail_utility import *

amount = float(input("How much money do you want to spend? "))

"""
Price List:
500g - $58.50
1000g - $98.50
"""

max_1kg, change_1 = calculate_max_quantity_and_change(98.5, amount)
max_500g, change_2 = calculate_max_quantity_and_change(58.5, change_1)

print(f"You can buy {max_1kg*1000+max_500g*500} grams of honey. You have ${change_2} left as your change.")
