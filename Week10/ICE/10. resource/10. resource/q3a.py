# Name: 
# Email ID:

# Write your code below:

def check_first(phone_num):
    if phone_num.isdigit() and len(phone_num) == 8:
        return True
    return False

def check_second(phone_num):
    if " " in phone_num:
        prefix, number = phone_num.split(" ")
        if prefix == "+65":
            if check_first(number):
                return True
    return False

def check_third(phone_num):
    if "(" in phone_num and ")" in phone_num:
        prefix, number = phone_num.split(")")
        if prefix == "(+65":
            if check_first(number):
                return True
    return False

            
with open("phone_book.txt", "r") as phone_book:
    for line in phone_book:
        name, phone_num = line.rstrip("\n").split("|")
        if  check_first(phone_num) or\
            check_second(phone_num) or\
            check_third(phone_num):
            
            print(f"{name}\t{phone_num}")