# Name:
# Email ID:

def check_hashtags(str_list):
    # Replace the code below with your implementation.
    if len(str_list) == 0:
        return False
    else:
        for element in str_list:
            if not (element[0] == "#" and (not " " in element)):
                return False
        return True
