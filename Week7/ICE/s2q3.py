def print_triangle(ch, num_rows):
    for row in range(num_rows):
        print(" "*(num_rows-(row+1))+ch*(row*2+1))

def print_frame(ch, num_rows, num_cols):
    print(ch*num_cols)
    if num_rows >= 3:
        for i in range(num_rows - 2):
            print(ch+' '*(num_cols - 2) + ch)
    print(ch*num_cols)
    

print_triangle('#', 5)
print_frame("*", 3, 4)
print_frame("#", 5, 6)