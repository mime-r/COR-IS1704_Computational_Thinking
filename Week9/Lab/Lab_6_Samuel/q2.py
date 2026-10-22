first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))

while not ((first > 0 and second > 0) and ((first + second) < 100)):
    print("Conditions not satisfied!\n")
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))

print("\nThanks!")