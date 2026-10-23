# Name: 
# Email ID:

# Write your code below:

def sum_up(file_name):
    num_sum = 0
    with open(file_name, 'r+') as my_file:
        for line in my_file:
            num_sum += float(line.rstrip("\n"))
    # return the num_sum        
    return num_sum