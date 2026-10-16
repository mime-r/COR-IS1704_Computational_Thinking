
# b) SOLUTION

student_status = input("Are you a student? ")

while not(student_status in ['YES', 'Yes', 'yes', 'NO', 'No', 'no']):
    print("Please enter a valid answer (YES, Yes, yes, NO, No or no).")
    student_status = input("Are you a student? ")

print("Got it!")