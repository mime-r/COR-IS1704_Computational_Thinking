# Name:
# Email ID:

def concatenate_emails(str_list):
    # Replace the code below with your implementation.
    email_builder = []
    for element in str_list:
        if (not " " in element) and (element.count("@") == 1):
            email_builder.append(element)
        
    return ';'.join(email_builder) if len(str_list) != 0 else ""