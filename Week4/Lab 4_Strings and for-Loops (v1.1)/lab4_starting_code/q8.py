## Q8
# ################################################################################
# The function below is for you to implement! 
def display_fibonacci(n):
    """
    This function takes in an integer n (greater or equal to 3). It prints out the 
    first n Fibonacci numbers, starting from 1. The function doesn’t return anything.
    """
    # Modify the code below to print the first n Fibonacci numbers
    # Assume n >= 3
    
    a_num, b_num, c_num = 1, 2, 0
    print(a_num, b_num, end=" ")
    for i in range(n-3):
        print(a_num + b_num, end=" ")
        c_num = a_num
        a_num = b_num
        b_num = c_num + b_num
    print("")

