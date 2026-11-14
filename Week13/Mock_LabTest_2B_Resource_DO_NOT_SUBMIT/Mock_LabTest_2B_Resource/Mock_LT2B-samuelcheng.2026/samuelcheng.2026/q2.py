def check_age(student_list):
    # Modify the code below.
    for student_profile in student_list:
        name, gender, age = student_profile
        if gender == 'M' and int(age) <= 20:
            return False
    return True
   
