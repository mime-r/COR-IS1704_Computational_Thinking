def find_students(students: list, criteria: list, criteria_indices: list):
    list_constructor = []
    combined_list = []
    if not criteria:
        return []

    index = 0
    for c in criteria:
        combined_list.append([criteria[index], criteria_indices[index]])
        index += 1

    for student in students:
        matched = True
        for c, index in combined_list: # or zip(criteria, criteria_indices)
            if student[index] != c:
                matched = False
        if matched:
            list_constructor.append(student)

    return list_constructor

students = [
    ["Alice", 20, "A"],
    ["Bob", 22, "B"],
    ["Charlie", 20, "A"],
    ["David", 23, "C"]
]

criteria = ["B", 22]
criteria_indices = [2, 1]  # Indices corresponding to grade and age
print(find_students(students, criteria, criteria_indices))