# Name: 
# Email ID: 

# The following dictionary is given.
gpa_dict = {'George Leung':3.4, 'Eric Wong':3.9, 'Michelle Lee': 3.1}

# --------------------------------------
# Write your code below:

from q2a import display_all_gpas as display

print("Current GPA information:\n")
display(gpa_dict)

name = input("\nWhose GPA do you want to change? ")

while name not in gpa_dict:
    print("Sorry! This student doesn't exist.\n")
    name = input("Whose GPA do you want to change? ")

gpa_dict[name] = float(input("What's the new GPA? "))
print("Thanks! GPA has changed.")
print("\nThe new GPA information:\n")
display(gpa_dict)




