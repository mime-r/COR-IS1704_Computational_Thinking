## Q2 Prime Numbers
# write your code below


def check_prime(num):
    for i in range(2, num):
        if num % i == 0:
            return False
    return True
    
def create_prime_dict(input_list):
    my_dict = {}
    for num in input_list:
        my_dict[num] = check_prime(num)
    return my_dict