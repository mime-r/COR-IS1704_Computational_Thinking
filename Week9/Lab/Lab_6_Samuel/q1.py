gender = input("What's your gender? Please enter M or F: ")

while not gender in ['M', 'F']:
    print("Wrong input!\n")
    gender = input("What's your gender? Please enter M or F: ")

print(f"Thanks! Your gender is {"male" if gender == "M" else "female"}.")