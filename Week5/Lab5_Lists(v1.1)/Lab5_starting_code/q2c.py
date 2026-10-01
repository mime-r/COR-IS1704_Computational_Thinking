### Q2 List of Numbers
## c)
# Write your code below:
##############################################################

# or get_sum_of_multiples as dictated by the question
def get_sum_multiples(int_list: list, n: int) -> int:
    multiples_list = []
    for number in int_list:
        if number % n == 0:
            multiples_list.append(number)
    return sum(multiples_list)







##############################################################
# Test Cases to test your code
# DO NOT MODIFY THE TEST CODES

print('Test Case 1')
print('-' * 11)
print('Expected: 24')
print('Actual:   ' + str(get_sum_multiples([2, 4, 5, 9, 13, 15], 3)))

print('\nTest Case 2')
print('-' * 11)
print('Expected: 20')
print('Actual:   ' + str(get_sum_multiples([2, 4, 5, 9, 13, 15], 5)))
