with open('temperatures.txt', 'r') as temperatures_file:
    patient_list = [element.rstrip("\n").split("\t") for element in temperatures_file]
    for patient in patient_list:
        current_patient, temp_list = patient[0], [float(temp) for temp in patient[1:]]
        lowest, highest = min(temp_list), max(temp_list)
        print(f"{current_patient}: {lowest}, {highest}")