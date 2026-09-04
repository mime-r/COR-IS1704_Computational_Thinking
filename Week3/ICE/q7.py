def get_discount_rate(num_boxes: int) -> float:
    if num_boxes >= 5:
        return 0.2
    elif 2 <= num_boxes <= 4:
        return 0.1
    else:
        return 0.0

def calculate_total_amount(brand: str, num_boxes: int) -> float:
    if brand == "Tung Lok":
        return 55.4 * num_boxes * (1 - get_discount_rate(num_boxes))
    elif brand == "Man Fu Yuan":
        return 59.6 * num_boxes * (1 - get_discount_rate(num_boxes))
    else:
        return 0.0
    

brand = input("Which brand do you want to buy? ")
num_boxes = int(input("How many boxes do you want to buy? "))
print(f"You need to pay ${calculate_total_amount(brand, num_boxes)}")