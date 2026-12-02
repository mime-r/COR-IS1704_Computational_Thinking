# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def find_distinct_letters(a_str):
    unique = []
    for char in a_str:
        if char not in unique:
            unique.append(char)
    return len(unique)

def verify_tags(tags):
    """
    Verify a list of warehouse tags.
 
    Each tag is a 9-character string in the format:
        <parcel_id><weight_code><parity_char>
    where:
        parcel_id   - 5 uppercase letters identifying the parcel
        weight_code - 3 digits representing the weight in grams
        parity_char - 'E' if the weight is even, 'O' if the weight is odd
 
    A tag is valid only if both conditions hold:
        1. parity_char correctly matches the parity of the weight.
        2. parcel_id contains at least 3 distinct letters.
 
    Args:
        tags (list[str]): A list of tag strings. May be empty.
    Returns:
        list[tuple(str, int, bool)]: A list of (parcel_id, weight, is_valid)
             tuples, one per tag, in the same order as tags.
    """
    store_list = []
    for tag in tags:
        parcel_id = tag[:5]
        weight_code = tag[5:8]
        parity_char = tag[8:]
        valid = True
        
        if not parcel_id.isupper() and find_distinct_letters(parcel_id) < 3:
            valid = False
        else:
            if int(weight_code) % 2 == 0 and parity_char == 'O':
                valid = False
            elif int(weight_code) % 2 == 1 and parity_char == 'E':
                valid = False
        store_list.append((parcel_id, int(weight_code), valid))
    
    # Modify the code below.
    return store_list
