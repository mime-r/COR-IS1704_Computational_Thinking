def digits_in_string(word):
    counter = 0
    for char in word:
        if char.isdigit():
            counter += 1
    return counter

def get_strings_with_digits(str_list, t):
    index = 0
    total_digits = 0
    
    while index < len(str_list) and total_digits <= t:
        total_digits += digits_in_string(str_list[index])
        index += 1
        
    return str_list[:index]
