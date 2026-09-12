def pad_message(msg: str, width: int) -> str:
    if len(msg) < width:
        return " " * (width - len(msg)) + msg
    elif len(msg) > width:
        return msg[:width]
    else:
        return ""

print(pad_message("COR-IS1704 Lab 4", 20))
print(pad_message("COR-IS1704 Lab 4", 8))
print(pad_message("hello", 20))
print(pad_message("python programming", 20))
print(pad_message("Hello World! I enjoy programming in Python.",20))
