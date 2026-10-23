# Name: 
# Email ID:

# Write your code below:

def check_same_author(file_name):
    author_reference = ""
    with open(file_name, "r") as my_file:
        for line in my_file:
            title, author, price = line.rstrip("\n").split("\t")
            if not author_reference:
                author_reference = author
            elif author != author_reference:
                return False
    return True