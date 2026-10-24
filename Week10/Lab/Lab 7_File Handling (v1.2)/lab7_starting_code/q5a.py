### Q5a: Matrix

# Write your code below:

def get_matrix(matrix_file):
    with open(matrix_file, 'r') as data:
        raw_data = [element.rstrip("\n").split(" ") for element in data]
        float_list = [[float(item) for item in row] for row in raw_data]
        return float_list
