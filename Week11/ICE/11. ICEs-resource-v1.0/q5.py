# Name: 
# Email ID: 

#--------------------------------
# Write your code below

with open("phone_numbers.txt", "r") as phone_book:
    phone_dict = {}
    for line in phone_book.readlines():
        name, number = line.rstrip("\n").split("|")
        if name in phone_dict:
            phone_dict[name].append(number)
        else:
            phone_dict[name] = [number]

user_input = input("Enter a person's name: ")
if user_input in phone_dict:
    phone_num_list = phone_dict[user_input]
    print(f"{user_input} has {len(phone_num_list)} number(s):")
    for num in phone_num_list:
        print(f"\t{num}")
else:
    print(f"{user_input} cannot be found in our database.")