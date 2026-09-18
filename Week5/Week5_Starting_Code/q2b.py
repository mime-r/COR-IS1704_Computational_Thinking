# Name:
# Email ID:

def extract_multiple_email_ids(email_addresses):
    # Replace the code below with your implementation.
    for address in email_addresses.split(';'):
        print(address[:address.find('@')] if address.find('@') != -1 else "")
    return None
