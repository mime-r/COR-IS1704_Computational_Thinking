## Q1a Substitution Cipher
# write your code below

def encrypt(my_dict, msg):
    encrypted_message = ""
    for char in msg:
        if char == " ":
            encrypted_message += " "
        else:
            encrypted_message += my_dict[char]
    return encrypted_message