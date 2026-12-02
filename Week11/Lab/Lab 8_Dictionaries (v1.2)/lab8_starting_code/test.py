with open('employees.txt', 'r') as my_file:
    # my_file.readline()
    for line in my_file:
        print(line.rstrip("\n").split())