# Name:
# Email ID:

def extract_email_id(email_address):
    # Replace the code below with your implementation.

    return email_address[:email_address.find('@')] if email_address.find('@') != -1 else ""
