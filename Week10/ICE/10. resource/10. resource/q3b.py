# Name: 
# Email ID:

# Write your code below:

with open("phone_book.txt", "r") as phone_book:
    name_list, num_list = [], []
    for line in phone_book:
        name, phone_num = line.rstrip("\n").split("|")
        if name in name_list:
            num_list[name_list.index(name)].append(phone_num)
        else:
            name_list.append(name)
            num_list.append([phone_num])

with open("phone_book_reorganised.txt", "w") as new_phone_book:
    for index, name in enumerate(name_list):
        new_phone_book.write(f"{name}\n{"\n".join(num_list[index])}\n\n")