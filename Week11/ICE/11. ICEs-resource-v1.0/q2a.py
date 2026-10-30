# Name: 
# Email ID: 

def display_all_gpas(gpa_dict):
    print("Student Name\tStudent GPA")
    print("------------\t-----------")
    for key, value in gpa_dict.items():
        print(f"{key}\t{value}")