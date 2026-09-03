# Lab2_Q5
# ########################################
# # lab2_Q5_part1: Write your code below:

def calculate_price_after_discount(unit_price, quantity, discount):
    return unit_price * quantity * (1 - discount / 100)







# ########################################
# lab2_Q5_part2: Write your code below:

milk_after_discount = calculate_price_after_discount(5.95, 2, 10)
rice_after_discount = calculate_price_after_discount(6.5, 1, 5)
eggs_after_discount = calculate_price_after_discount(2.4, 2, 0)
kaya_after_discount = calculate_price_after_discount(3.95, 3, 15)

total_shopping_cart = milk_after_discount + rice_after_discount + eggs_after_discount + kaya_after_discount

print(f'The total of your shopping cart after discount is ${round(total_shopping_cart, 2)}')


