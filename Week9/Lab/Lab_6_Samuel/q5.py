first = input("Enter the first string :")
second = input("Enter the second string :")

def check(first, second):

    # Neither string contains a space
    if " " in list(first) and " " in list(second):
        return True

    # The second string is longer than the first string
    elif len(second) <= len(first):
        return True

    # Every character in the first string can be found in the second string
    elif not all([char in list(second) for char in first]):
        return True

    return False


while check(first, second):
    print("Conditions not satisfied!\n")
    first = input("Enter the first string :")
    second = input("Enter the second string :")

print("\nBingo!")