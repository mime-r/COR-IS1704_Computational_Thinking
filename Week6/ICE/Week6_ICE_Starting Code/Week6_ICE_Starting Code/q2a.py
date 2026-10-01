# Name:
# Email ID:

def get_unique_titles(books_list):
    # Replace the code below with your implementation.
    list_of_book_names = [item[0] for item in books_list]
    unique_names = []
    for name in list_of_book_names:
        if name not in unique_names:
            unique_names.append(name)
    return unique_names