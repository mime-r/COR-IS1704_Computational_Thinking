# Name: 
# Email ID: 

def read_into_dict(filename):
    full_list = {}
    with open(filename, 'r') as my_file:
        for line in my_file.readlines():
            key, value = line.rstrip("\n").split("\t")
            full_list[key] = value
    return full_list