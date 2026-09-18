# Name:
# Email ID:

def get_avg_len(str_list) :
    # Replace the code below with your implementation.
    
    return (sum([len(element) for element in str_list])/len(str_list)) if str_list != [] else 0
