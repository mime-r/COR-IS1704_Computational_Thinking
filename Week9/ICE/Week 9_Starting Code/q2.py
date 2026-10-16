
### Q2: Integers

integer_list = []

integer_input = int(input("Enter an integer: "))
integer_list.append(integer_input)

while integer_input >= 0:
    integer_input = int(input("Enter an integer: "))
    integer_list.append(integer_input)

odd_positive_list = []
for i in integer_list:
    if i > 0 and i % 2 == 1:
        odd_positive_list.append(str(i))

print(f"""Thanks!
The odd positive integers you have entered are the following:
{', '.join(odd_positive_list)}""")