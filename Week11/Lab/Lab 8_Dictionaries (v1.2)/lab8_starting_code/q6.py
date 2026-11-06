with open("employees.txt", "r") as employees:
    employee_list = []
    for line in employees:
        id_num, name, *etc = line.rstrip("\n").split("\t") # args to catch everything after
        builder = {
            "id_num": id_num.split(":")[1],
            "name": name.split(":")[1],
        }
        for element in etc:
            k, v = element.split(":")
            builder[k] = v
        employee_list.append(builder)

repeat = True

while repeat:
    employee_id = input("Enter an employee ID: ")
    found = False
    for employee in employee_list:
        if employee_id == employee['id_num']:
            current_employee = employee
            found = True
            break

    if found:
        print(f"This employee is {current_employee['name']}.")
        user_input = input("\tEnter a field name or 'S' to stop: ")
        while user_input != 'S':
            if user_input in current_employee.keys():
                print(f"\tThe {user_input} is {current_employee[user_input]}.")
            else:
                print("\tNot found!")
            user_input = input("\tEnter a field name or 'S' to stop: ")
    else:
        print("Not found!")
    repeat = input("\nDo you want to search for another employee? [Y|N]:") == "Y"

print("\nGood-bye!")