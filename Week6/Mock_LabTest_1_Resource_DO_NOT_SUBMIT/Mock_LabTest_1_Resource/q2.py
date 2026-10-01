# =====
# q2.py
# =====
# Name: Samuel Cheng
# Email ID: samuelcheng.2026

def add_first_odd_digits(str_list):
    # modify the code below
    sum_of_odd = 0
    if not str_list:
        return 0
    for element in str_list:
        for char in element:
            if char.isdigit():
                if int(char) % 2 == 1:
                    sum_of_odd += int(char)
                    break
    return sum_of_odd
