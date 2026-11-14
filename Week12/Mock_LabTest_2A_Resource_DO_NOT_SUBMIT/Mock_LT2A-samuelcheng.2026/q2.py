# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def get_reversed_list(num_list):
    # Modify the code below.
    fixed_list = num_list[::-1]
    for index in range(len(fixed_list)):
        fixed_list[index] = fixed_list[index] - 2*fixed_list[index]
    return fixed_list