# Name:
# Email ID:

def is_valid_username(username):
    # Replace the code below with your implementation.
    if username == "" or username.find(" ") != -1:
        return False
    if len(username) > 8:
        return False
    for char in username:
        if char.isupper():
            return False
        if not char.isalnum() and char not in ["_", ".", "!", "#", "$", "%", "?"]:
            return False
    return True
