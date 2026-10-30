# Name: 
# Email ID: 

#--------------------------------
# Write your code below

with open("students.txt", "r") as student_file:
    student_list = {}
    for line in student_file:
        name, emailid, birthdate, gender = line.rstrip("\n").split("\t")
        student_list[emailid] = [name, gender, birthdate]


def check(user_input, student_list):
    if user_input not in student_list:
        print("This is not a valid email ID.")
    else:
        print(f"This student is {student_list[user_input][0]}, {"male" if student_list[user_input][1] == "M" else "female"}, born on {student_list[user_input][2]}.")

user_input = input("Please enter an email ID: ")

check(user_input, student_list)

continue_status = input("\nDo you want to continue? [Y|N] :") == "Y"
while continue_status:
    user_input = input("\nPlease enter an email ID: ")
    check(user_input, student_list)
    continue_status = input("\nDo you want to continue? [Y|N] :") == "Y"

print("Good-bye!")