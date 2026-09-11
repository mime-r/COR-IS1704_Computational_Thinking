password_input = input("Input a password: ")
strong_bool = True

if not len(password_input) >= 8:
    strong_bool = False

if not any(char.islower() for char in password_input):
    strong_bool = False

if not any(char.isupper() for char in password_input):
    strong_bool = False

if not any(char.isnumeric() for char in password_input):
    strong_bool = False

if not any(not char.isalnum() for char in password_input):
    strong_bool = False

print(strong_bool)