# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def process_numbers(input_filename, output_filename):
    # Modify the code below.
    groups_of_nums = []
    with open(input_filename, "r") as input_file:
        for index, line in enumerate(input_file.readlines()):
            groups_of_nums.append([])
            for group in line.rstrip("\n").split("#"):
                groups_of_nums[index].append(group)
    
    with open(output_filename, "w") as output_file:
        all_averages = []
        for line_group in groups_of_nums:
            constructor = f"{len(line_group)}: "
            constructor_list = []
            for group in line_group:
                splitted_group = [float(i) for i in group.split(" ")]
                average = sum(splitted_group)/len(splitted_group)
                all_averages.append(average)
                constructor_list.append(str(round(average, 1)))
            constructor += '#'.join(constructor_list)
            output_file.write(f"{constructor}\n")
        output_file.write(f"Total number of groups: {len(all_averages)}\nMaximum average: {float(max(all_averages))}")





