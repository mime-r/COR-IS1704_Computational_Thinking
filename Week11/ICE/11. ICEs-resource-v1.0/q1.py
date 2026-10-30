# Name: 
# Email ID: 

book_author_dict = {"Harry Potter and the Sorcerer's Stone":'J.K. Rowling', 
               "Turtles All the Way Down":'John Green',
               "Animal Farm and 1984":'George Orwell',
               "The Da Vinci Code":'Dan Brown',
               "Harry Potter and the Goblet of Fire":'J.K. Rowling',
               "Origin":'Dan Brown'}

# -----------------------
# Write your code below

user_input = input("Do you want to search for the author of a book? [Y|N]") == "Y"

while user_input:
    search = input("Please enter a book title :")
    if search in book_author_dict:
        print(f"The author of the book is {book_author_dict[search]}")
    else:
        print("Not found!")
    user_input = input("\nDo you want to continue? [Y|N]") == "Y"
    
print("Good-bye!")

