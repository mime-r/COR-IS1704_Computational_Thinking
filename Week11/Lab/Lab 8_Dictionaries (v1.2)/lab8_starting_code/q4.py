## Q4 Students and Schools
# write your code below

def get_students_by_school(student_dict):
    school_names = []
    sorted_list = []
    
    for name, school in student_dict.items():
        if school in school_names:
            sorted_list[school_names.index(school)].append(name)
        else:
            school_names.append(school)
            sorted_list.append([name])
    
    return dict(zip(school_names, sorted_list))