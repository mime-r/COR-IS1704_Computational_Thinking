# Name: 
# Email ID: 

# The following dictionary is given.
gpa_dict = {'George Leung':3.4, 'Eric Wong':3.9, 'Michelle Lee':3.1}

#-------------------------------------------------------------------
# Write your code below

from q2a import display_all_gpas as display

print("Current GPA information:\n")
display(gpa_dict)

name = input("\nWhose GPA do you want to add? ")

while name in gpa_dict:
    print("Sorry! This student already exists.\n")
    name = input("Whose GPA do you want to add? ")

gpa_dict[name] = float(input(f"What's the GPA of {name}? "))
print("Thanks! GPA has been added.")
print("\nThe new GPA information:\n")
display(gpa_dict)



