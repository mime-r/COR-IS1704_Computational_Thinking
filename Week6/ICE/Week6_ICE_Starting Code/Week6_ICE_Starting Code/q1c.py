# Name:
# Email ID:

def check_numbers(int_list_1 ,int_list_2):
    # Replace the code below with your implementation.
    overall_flag = []
    for num1 in int_list_1:
        individual_flag = False
        for num2 in int_list_2:
            if num2 != 0 and num1 % num2 == 0:
                individual_flag = True
                break
        overall_flag.append(individual_flag)

    return all(overall_flag)