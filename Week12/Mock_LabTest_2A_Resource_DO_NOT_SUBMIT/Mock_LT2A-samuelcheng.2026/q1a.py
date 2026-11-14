# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def find_last_letter(my_str):
    # Modify the code below.
    found = -1
    for char in range(len(my_str)-1, -1, -1):
        if my_str[char].isalpha():
            found = char
            break
            
    return found