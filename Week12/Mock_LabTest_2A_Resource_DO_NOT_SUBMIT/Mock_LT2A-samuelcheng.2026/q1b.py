# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def find_second_letter(my_str):
    # Write your code below
    found = -1
    next = False
    for char in range(len(my_str)):
        if my_str[char].isalpha():
            if next:
                found = char
                break
            else:
                next = True
        
    return found

