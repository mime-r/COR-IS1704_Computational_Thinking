import random

ran_number = random.randint(1, 100)

guess = int(input("Enter your guess (between 1 and 100) :"))

while guess != ran_number:
    print(f"Your guess is too {"low" if guess < ran_number else "high"}!\n")
    guess = int(input("Enter your guess (between 1 and 100) :"))

print("\nBingo!")