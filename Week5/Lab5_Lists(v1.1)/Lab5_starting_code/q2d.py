### Q2 List of Numbers
## d)
# Write your code below:
##############################################################

import math

def get_prime_numbers(num_list: int, sep: str) -> str:
    prime_number_list = []
    is_prime = lambda num: num > 1 and all(num % i != 0 for i in range(2, int(num**0.5) + 1)) # haha

    for number in num_list:
        if is_prime(number):
            prime_number_list.append(str(number))

    return sep.join(prime_number_list)


##############################################################
# Test Cases to test your code
# DO NOT MODIFY THE TEST CODES

print('Test Case 1')
print('-' * 11)
print('Expected: 2-7-11-19')
print('Actual:   ' + str(get_prime_numbers([2, 4, 7, 9, 11, 16, 19, 21], '-')))

print('\nTest Case 2')
print('-' * 11)
print('Expected: 3')
print('Actual:   ' + str(get_prime_numbers([3, 4, 8, 9, 12, 16], '*')))
