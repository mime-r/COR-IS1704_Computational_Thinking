### Q2c: Universities 
# Write your code below:

def search_with_keyword(file_name, keyword):
    acronym_of_universities = []
    with open(file_name, 'r') as my_file:
        for line in my_file:
            name_of_a_university, acronym, year_founded, number_of_undergraduate_students = line.rstrip("\n").split("\t")
            if keyword.lower() in name_of_a_university.lower():
                acronym_of_universities.append(acronym)
    return acronym_of_universities

