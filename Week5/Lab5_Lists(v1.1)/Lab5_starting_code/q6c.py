### Q6 More on Lists
## c)
# Write your code below:
##############################################################

def get_non_common_strings(str_list1: list, str_list2: list):
    return [element for element in str_list1 + str_list2 if (element not in str_list1) or (element not in str_list2)]








##############################################################
# Test Cases to test your code
# DO NOT MODIFY THE TEST CODES

r_list = get_non_common_strings(["a", "b", "c", "d"], ["b", "d", "e", "f"])
print("Expected: ['a', 'c', 'e', 'f']")
print("Actual  : " + str(r_list))
print()