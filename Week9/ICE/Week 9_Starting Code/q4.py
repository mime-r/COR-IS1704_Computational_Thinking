
### Q4: Reset PIN

initial_pin = input("Enter your new PIN: ")
second_pin = input("Confirm your new PIN: ")

def check(initial, second):
    ERROR_MESSAGE = ""
    flag = True
    if len(initial) < 6:
        ERROR_MESSAGE += "\t— The PIN number is too short.\n"
        flag = False
    elif len(initial) > 6:
        ERROR_MESSAGE += "\t— The PIN number is too long.\n"
        flag = False
    if not initial.isdigit():
        ERROR_MESSAGE += "\t— The PIN number contains a non-digit character.\n"
        flag = False
    if initial != second:
        ERROR_MESSAGE += "\t— The second PIN doesn't match the first PIN.\n"
        flag = False
    return flag, ERROR_MESSAGE
    
    
while not(check(initial_pin, second_pin)[0]):
    print("Sorry! The following errors are detected:")
    print(check(initial_pin, second_pin)[1])
    initial_pin = input("Enter your new PIN: ")
    second_pin = input("Confirm your new PIN: ")

print("\nThanks! Your new PIN has been set!")