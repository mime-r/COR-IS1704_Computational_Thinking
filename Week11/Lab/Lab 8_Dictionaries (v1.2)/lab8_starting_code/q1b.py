## Q1b Substitution Cipher
# write your code below

def decrypt(my_dict, encrypted_msg):
    decrypted_msg = ""
    for char in encrypted_msg:
        if char == " ":
            decrypted_msg += " "
        else:
            
            decrypted_msg += list(my_dict.keys())[list(my_dict.values()).index(char)]
    return decrypted_msg