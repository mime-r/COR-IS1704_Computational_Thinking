from random import randint as r

cont_practice = input("Do you want to practice multiplication table? Please enter Y or N :")

while cont_practice != "N" and cont_practice == "N": # prevents invalid input from working
    x, y = r(1, 9), r(1, 9)
    ans = x * y
    user_attempt = int(input(f"What's the result of {x} times {y}? "))

    while user_attempt != ans:
        user_attempt = int(input(f"Wrong answer! Please try again :"))

    print("You are right!")
    cont_practice = input("\nDo you want to continue your practice? Please enter Y or N :")
    print()

if cont_practice == "N": # Ensures either Y or N
    print("Good-bye!")