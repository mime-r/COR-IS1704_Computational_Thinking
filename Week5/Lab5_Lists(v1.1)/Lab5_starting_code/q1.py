## Q1 Initials
# Write your code below:
##############################

people_names = [input(f"Participant {names + 1}: ") for names in range(int(input("How many people will attend the meeting? ")))]

print("\n\nThe initials of the participants are as follows:")\

for name in people_names:
    print(''.join([word[0] for word in name.split(' ')]) for name in people_names)

