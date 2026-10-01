# Name:
# Email ID:

def get_larger_values(num_list):
    # Replace the code below with your implementation.
    average_num = sum(num_list) / len(num_list)
    return [item for item in num_list if item > average_num]
