# Method 1
print('-'.join(tuple(input("Enter a message :"))))

# Method 2
input_string = input("Enter a message :")
for index, ch in enumerate(input_string):
    if index != len(input_string) - 1:
        print(ch, end = '-')
    else:
        print(ch)

# Method 3
index = 0
input_string = input("Enter a message :")
for ch in input_string:
    if index != len(input_string)-1:
        print(ch, end = '-')
    else:
        print(ch)
    index += 1