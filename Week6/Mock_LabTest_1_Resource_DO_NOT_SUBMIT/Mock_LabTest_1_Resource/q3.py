# =====
# q3.py
# =====
# Name: Samuel Cheng
# Email ID: samuelcheng.2026

def pad_strings(str_list, ch):
    # modify the code below
    if not str_list:
        return []
    front_pad = len(str_list) - 1
    pad_constructor = []

    longest_length = max([len(element) for element in str_list])

    # add_to_pad_constructor = lambda phrase, char: pad_constructor.append(" " * front_pad + phrase + char * (longest_length-len(phrase)))

    for element in str_list:
        # add_to_pad_constructor(element, ch)
        pad_constructor.append(" " * front_pad + element + ch * (longest_length-len(element))) # Simplified
        front_pad -= 1

    return pad_constructor
