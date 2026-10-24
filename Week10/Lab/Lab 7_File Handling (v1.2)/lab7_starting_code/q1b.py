### Q1b Reading Files
# Write your code below:

def print_alternate_columns(file_name):
    file_list = []
    with open(file_name, 'r') as my_file:
        for line in my_file:
            file_list.append(line.rstrip("\n").split("&"))
    file_list = [line[::2] for line in file_list] # Filter, leaving only odd columns
    print('\n'.join(['&'.join(word) for word in file_list]))