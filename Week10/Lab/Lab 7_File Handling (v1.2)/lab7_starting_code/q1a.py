## Q1 Reading Files
# Write your code below:
##############################

def print_alternate_lines(file_name):
    file_list = []
    with open(file_name, 'r') as my_file:
        for line in my_file:
            file_list.append(line)
    print(''.join(line for line in file_list[::2]))




