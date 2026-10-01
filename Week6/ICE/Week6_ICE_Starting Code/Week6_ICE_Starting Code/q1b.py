# Name:
# Email ID:

def merge_list(list1,list2):
    # Replace the code below with your implementation.
    min_length = min([len(list1), len(list2)])
    out_list = []
    extra_list = []
    if len(list1) > min_length:
        extra_list = list1[min_length:]
    elif len(list2) > min_length:
        extra_list = list2[min_length:]
    for i in range(min_length):
        out_list.append(list1[i])
        out_list.append(list2[i])
    

    return out_list + extra_list