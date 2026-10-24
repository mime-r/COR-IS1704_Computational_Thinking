### Q5b: Matrix

# Write your code below:

import copy

def get_matrix_transpose(matrix_file):
    with open(matrix_file, 'r') as data:
        raw_data = [element.rstrip("\n").split(" ") for element in data]
        float_list = [[float(item) for item in row] for row in raw_data]
        
        num_rows = len(float_list)
        num_columns = len(float_list[1])
        new_list = [[0.0] * num_columns for _ in float_list]
        
        for i in range(num_rows):
            for j in range(num_columns): # works for non-square matrix too
                new_list[i][j] = float_list[j][i]
        
        return new_list