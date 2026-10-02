def transform_string(a_str: str):
    b_str = ""
    no_uppercase, no_lowercase, no_digits, no_symbols = 0, 0, 0, 0
    for char in a_str:
        if char.isupper():
            b_str += 'L'
            no_uppercase += 1
        elif char.islower():
            b_str += 'l'
            no_lowercase += 1
        elif char.isdigit():
            b_str += 'd'
            no_digits += 1
        else:
            b_str += 's'
            no_symbols += 1
    print(f"""Number of uppercase letters: {no_uppercase}

Number of lowercase letters: {no_lowercase}

Number of digits: {no_digits}

Number of symbols: {no_symbols}
""")
    return b_str

print(transform_string("IS1704 is a fun module"))