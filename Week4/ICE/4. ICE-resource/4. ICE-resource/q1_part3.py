def print_message(msg: str, sep: str):
    for index, ch in enumerate(msg):
        if index != len(msg) - 1:
            print(ch, end = sep)
        else:
            print(ch)

print_message(input("Enter a message :"), input("Enter a separator :"))