### Q6 More on Lists
## b)
# Write your code below:
##############################################################

def get_larger_numbers(num_list1: list, num_list2: list):
    return [a for a, b in zip(num_list1, num_list2) if a > b]






##############################################################
# Test Cases to test your code
# DO NOT MODIFY THE TEST CODES

r_list = get_larger_numbers([4, 6, 10], [1, 3, 5])
print("Expected: [6, 10]")
print("Actual  : " + str(r_list))
print()
