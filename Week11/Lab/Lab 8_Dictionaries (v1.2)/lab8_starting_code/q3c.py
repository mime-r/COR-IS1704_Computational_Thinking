with open("facilities.txt", "r") as facilities:
    full_dict = {}
    for line in facilities:
        school, room_number, capacity, has_projector = line.rstrip("\n").split("\t")[:4]
        
        if school not in full_dict.keys():
            full_dict[school] = [[room_number, capacity, has_projector]]
        else:
            full_dict[school].append([room_number, capacity, has_projector])

user_input = input("Do you want to search for the facilities within a school? [Y|N] :") == "Y"

while user_input:
    school_input = input("Enter the school [LKCSB|SOE|SOL|SOA|SCIS] :")
    if school_input not in full_dict.keys():
        print("School not found.")
    else:
        min_capacity = int(input("Enter the minimum capacity you need:"))
        filtered = []
        for element in full_dict[school_input]:
            room_number, capacity, has_projector = element
            if int(capacity) >= min_capacity:
                filtered.append([room_number, capacity, has_projector])
        
        print(f"The following facilities with a capacity of {min_capacity} or above are found in {school_input}:")
        print("\tRoom #\tCap\tProjector?\n\t------\t---\t----------")
        for element in filtered:
            room_number, capacity, has_projector = element
            print(f"\t{room_number}\t{capacity}\t{has_projector}")
        
    user_input = input("\nDo you want to search for the facilities within a school? [Y|N] :") == "Y"
print("Good-bye!")