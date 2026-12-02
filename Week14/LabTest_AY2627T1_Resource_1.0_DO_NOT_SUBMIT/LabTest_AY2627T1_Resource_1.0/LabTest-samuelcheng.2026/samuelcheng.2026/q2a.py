# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def classify_messages(messages):
    """
    Classifies a list of messages according to rules specified in the test paper.

    Args:
        messages (list[str]): a list of messages of type string.
    
    Returns:
        list[tuple]: A list of tuples. 
        Each tuple contains the message associated to a category:
        - 'E' : empty message
        - 'U' : urgent message
        - 'Q' : question
        - 'L' : long message
        - 'N' : normal message
    """
    list_of_messages = []
    for message in messages:
        if not message:
            list_of_messages.append((message, 'E'))
        elif message.startswith('URGENT: '):
            list_of_messages.append((message, 'U'))
        elif message[-1:] == "?":
            list_of_messages.append((message, 'Q'))
        elif len(message) > 25:
            list_of_messages.append((message, 'L'))
        else:
            list_of_messages.append((message, 'N'))
    # Modify the code below.
    return list_of_messages
