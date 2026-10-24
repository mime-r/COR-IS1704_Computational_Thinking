### Q2b: Universities 
# Write your code below:

def get_average_num_students(file_name):
    sum_of_students = 0
    num_of_universities = 0
    with open(file_name, 'r') as my_file:
        for line in my_file:
            name_of_a_university, acronym, year_founded, number_of_undergraduate_students = line.rstrip("\n").split("\t")
            sum_of_students += int(number_of_undergraduate_students)
            num_of_universities += 1
    return sum_of_students / num_of_universities
