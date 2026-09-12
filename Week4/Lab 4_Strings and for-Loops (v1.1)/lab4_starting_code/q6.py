## Q6
######################################################################################
# This code is provided to you. DO NOT MODIFY THE CODE!
def calculate_price_after_discount(unit_price, quantity, discount_rate):
    """
    This function takes in the unit price, quantity and discount rate of an item.
    It returns the total price after discount for the item.
    Parameters:
        - unit_price (float): The unit price of the item.
        - quantity (int): The quantity of the item being purchased.
        - discount_rate (float): The percentage of discount. E.g., if there's a 
          10% discount, then discount_rate is set to 10.
    Return:
        - The total price of the item with the specified quantity after discount.
    """
    return (unit_price * quantity * (1 - discount_rate/100))

######################################################################################
# Write your solution below for Part A:

total = 0

item_num = int(input("How many items do you want to check out? "))
for i in range(item_num):
    print(f"Enter the details of Item {i + 1}")
    input("\tWhat's this item? ") # item name not being used, so not assigning to variable
    unit_price = float(input("\tWhat's the unit price of this item? $"))
    quantity = int(input("\tWhat's the quantity of this item? "))
    discount_status = input("\tDoes this item have any discount? [yes|no] ") == "yes"
    discount_rate = float(input("\tWhat's the percentage of discount (%)? ")) if discount_status else 0
    total += calculate_price_after_discount(unit_price, quantity, discount_rate)

print(f"The total amount you have to pay is ${total:.2f}")


######################################################################################
# Write your solution below for Part B:

total_before_discount = 0
total_after_discount = 0


item_num = int(input("How many items do you want to check out? "))
for i in range(item_num):
    print(f"Enter the details of Item {i + 1}")
    input("\tWhat's this item? ") # item name not being used, so not assigning to variable
    unit_price = float(input("\tWhat's the unit price of this item? $"))
    quantity = int(input("\tWhat's the quantity of this item? "))
    discount_status = input("\tDoes this item have any discount? [yes|no] ") == "yes"
    discount_rate = float(input("\tWhat's the percentage of discount (%)? ")) if discount_status else 0

    total_before_discount += quantity * unit_price
    total_after_discount += calculate_price_after_discount(unit_price, quantity, discount_rate)

print(f"The total amount you have to pay is ${total_after_discount:.2f}\nYou have saved ${(total_before_discount - total_after_discount):.2f}")


