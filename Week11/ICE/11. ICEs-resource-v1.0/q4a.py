# Name: 
# Email ID: 

#--------------------------------
# Write your code below

with open("students.txt", "r") as student_file:
    student_list = {}
    for line in student_file:
        name, emailid, birthdate, gender = line.rstrip("\n").split("\t")
        student_list[emailid] = birthdate

user_input = input("Please enter an email ID: ")
if user_input not in student_list:
    print("This is not a valid email ID.\n")
else:
    print(f"The birthdate of this student is {student_list[user_input]}")

continue_status = input("\nDo you want to continue? [Y|N] :") == "Y"
while continue_status:
    user_input = input("\nPlease enter an email ID: ")
    if user_input not in student_list:
        print("This is not a valid email ID.")
    else:
        print(f"The birthdate of this student is {student_list[emailid]}")
    continue_status = input("\nDo you want to continue? [Y|N] :") == "Y"

print("Good-bye!")