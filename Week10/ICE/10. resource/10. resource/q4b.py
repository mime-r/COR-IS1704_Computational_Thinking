# Name: 
# Email ID:

# Write your code below:

# Name: 
# Email ID:

# Write your code below:


with open("news.txt", "r") as news_file:
    news = []
    for line in news_file:
        formatted_line = line.rstrip("\n")
        news.append(formatted_line)

user_input = input("Do you want to search our news database? [Y|N] :")

while user_input != "N":
    keyword = input("Please enter a keyword or a keyphrase :").lower()
    found = []
    index = 1
    for line in news:
        if keyword in line.lower():
            found.append(line)
    if not found:
        print("\nThere is no matching headline!")
    else:
        print(f"\nThere are {len(found)} matching headlines:" if len(found) > 1 else f"\nThere is 1 matching headline:")

        for line in found:
            print(f"\t{index}. {line}")
            index += 1
    print()
    user_input = input("Do you want to search again? [Y|N] :")
    print()

print("Good-bye!")