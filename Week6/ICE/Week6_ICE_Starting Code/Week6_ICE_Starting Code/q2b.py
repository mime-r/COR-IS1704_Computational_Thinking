# Name:
# Email ID:


def get_titles_and_counts(books_list):
    unique_names = []
    unique_counter = []
    
    for book in books_list:
        name = book[0]
        quantity = book[3]
        
        if name not in unique_names:
            unique_names.append(name)
            unique_counter.append(quantity)
        else:
            index = unique_names.index(name)
            unique_counter[index] += quantity
            
    # Combine the two lists into a list of tuples to match the expected output
    result = []
    for i in range(len(unique_names)):
        result.append((unique_names[i], unique_counter[i]))
        
    return result