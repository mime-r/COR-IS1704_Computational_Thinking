
# c) SOLUTION
# check if a string is a valid name

name = input('Enter your name: ')


def check(name):
    individual_chars = []

    for char in name:
        individual_chars.append(char)

    for char in individual_chars:
        if not(char.isalpha() or char == " " ):
            return False

    return True

while not check(name):
    print("Please enter a valid name!")
    name = input('Enter your name: ')

print("Thank you!")


"""
while not(all(char.isalpha() or char == " " for char in list(name))):
    print("Please enter a valid name!")
    name = input('Enter your name: ')

print("Thank you!") 
"""