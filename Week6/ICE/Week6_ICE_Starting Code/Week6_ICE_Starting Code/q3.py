# Name:
# Email ID:

def retrieve_numbers(str_input):
    # Replace the code below with your implementation.
    string_constructor = ""
    
    for char in str_input:
        if char.isdigit():
            string_constructor += char
        else:
            if not string_constructor:
                continue
            if string_constructor[-1] != " ":
                string_constructor += " "
            
    return string_constructor