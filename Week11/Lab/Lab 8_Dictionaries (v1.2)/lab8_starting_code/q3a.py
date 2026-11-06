with open("facilities.txt", "r") as facilities:
    full_dict = {}
    for line in facilities:
        school, room_number, capacity, has_projector = line.rstrip("\n").split("\t")[:4]
        
        if school not in full_dict.keys():
            full_dict[school] = [[room_number, capacity, has_projector]]
        else:
            full_dict[school].append([room_number, capacity, has_projector])

user_input = input("Do you want to search for a facility? [Y|N] :") == "Y"

while user_input:
    school_input = input("Enter the school [LKCSB|SOE|SOL|SOA|SCIS] :")
    if school_input not in full_dict.keys():
        print("School not found.")
    else:
        room_num_input = input("Enter the room number :")
        
        school_all_rooms = full_dict[school_input]
        find_all_rooms = list(element[0] for element in full_dict[school_input])
        if room_num_input not in find_all_rooms:
            print("Room does not exist.")
        else:
            room_info = school_all_rooms[find_all_rooms.index(room_num_input)]
            print(f"{school_input} {room_num_input} has a capacity of {room_info[1]} and {"does not have" if room_info[2] == "no" else "has"} a projector.")
        
    user_input = input("\nDo you want to continue the search? [Y|N] :") == "Y"
print("Thanks for using our system!")