### Q2a: Universities 
# Write your code below:

def get_universities_founded_before(file_name, year):
    name_list = []
    with open(file_name, 'r') as my_file:
        for line in my_file:
            name_of_a_university, acronym, year_founded, number_of_undergraduate_students = line.rstrip("\n").split("\t")
            if int(year_founded) < year:
                name_list.append(name_of_a_university)
    return name_list

