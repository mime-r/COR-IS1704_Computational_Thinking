# Name: 
# Email ID:

# Write your code below:

keyword = input("Enter a keyword or a keyphrase:").lower()

with open("news.txt", "r") as news_file:
    index = 1
    for line in news_file:
        formatted_line = line.rstrip("\n")
        if keyword in formatted_line.lower():
            print(f"{index}. {formatted_line}")
            index += 1