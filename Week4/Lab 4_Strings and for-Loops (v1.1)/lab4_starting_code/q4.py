original_text = input("What's the original message? ")
encryption_method = ('a', 'e', 'i', 'o', 'u')
encrypted_text = ""

for char in original_text:
    found = False
    for index, element in enumerate(encryption_method):
        if char == element:
            encrypted_text += encryption_method[(index + 1) % len(encryption_method)]
            found = True
            break
    if not found:
        encrypted_text += char
    
print(f"The encrypted message is '{encrypted_text[::-1]}'")
