# Name: 
# Email ID:

# Write your code below:

def create_num_file(output_file, n):
    even_nums = []
    with open(output_file, 'w') as my_file:
        for i in range(0, n+1):
            if i % 2 == 0:
                    even_nums.append(str(i))
        my_file.write('\n'.join(even_nums))
    pass