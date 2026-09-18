# Name:
# Email ID:

def get_longest_str(str_list):
    largest_string, largest_length = "", 0
    if str_list == []:
        return ""
    else:
        for element in str_list:
            if len(element) > largest_length:
                largest_string = element
                largest_length = len(element)
            
    # Replace the code below with your implementation.
    return largest_string
