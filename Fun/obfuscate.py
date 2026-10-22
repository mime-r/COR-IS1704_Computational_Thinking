import base64
import marshal
import os
import random
import zlib


def get_next_filename(prefix: str = "obfuscated", extension: str = ".py") -> str:
    """Finds the next available index n for obfuscated-n.py in the current directory."""
    n = 1
    while os.path.exists(f"{prefix}-{n}{extension}"):
        n += 1
    return f"{prefix}-{n}{extension}"


def generate_confusing_name(length: int = 14) -> str:
    """Generates variable names using visually similar characters (O, 0, o)."""
    chars = ["O", "0", "o"]
    return "_" + "".join(random.choice(chars) for _ in range(length))


def obfuscate_layer_1_marshal_zlib(source_code: str) -> str:
    """Compiles source code to bytecode, compresses it, and XOR-encrypts it with a random key."""
    compiled_code = compile(source_code, "<string>", "exec")
    marshaled = marshal.dumps(compiled_code)
    compressed = zlib.compress(marshaled)

    key = random.randint(1, 255)
    xored = bytes([b ^ key for b in compressed])
    encoded_str = base64.b64encode(xored).decode("ascii")

    v_b64 = generate_confusing_name()
    v_zlib = generate_confusing_name()
    v_marshal = generate_confusing_name()
    v_raw = generate_confusing_name()
    v_key = generate_confusing_name()
    v_decomp = generate_confusing_name()

    return f"""
import base64 as {v_b64}
import zlib as {v_zlib}
import marshal as {v_marshal}

{v_raw} = {v_b64}.b64decode({repr(encoded_str)})
{v_key} = {key}
{v_decomp} = {v_zlib}.decompress(bytes([_b ^ {v_key} for _b in {v_raw}]))
exec({v_marshal}.loads({v_decomp}))
""".strip()


def obfuscate_layer_2_chr_eval(source_code: str) -> str:
    """Converts the payload into a dynamic tuple of character ASCII values evaluated via chr()."""
    ascii_values = tuple(ord(c) for c in source_code)

    v_tuple = generate_confusing_name()
    v_str = generate_confusing_name()
    v_chr = generate_confusing_name()

    return f"""
{v_tuple} = {ascii_values}
{v_chr} = chr
{v_str} = "".join([{v_chr}(_x) for _x in {v_tuple}])
exec({v_str})
""".strip()


def obfuscate_python_code(source_code: str, iterations: int = 2) -> str:
    """Applies multi-layered obfuscation to output runnable obfuscated Python code."""
    current_code = source_code

    for _ in range(iterations):
        current_code = obfuscate_layer_1_marshal_zlib(current_code)
        current_code = obfuscate_layer_2_chr_eval(current_code)

    return current_code


def obfuscate_and_save(source_code: str, iterations: int = 2) -> str:
    """Obfuscates source code and saves it to the next available obfuscated-n.py file."""
    obfuscated_code = obfuscate_python_code(source_code, iterations=iterations)
    output_filename = get_next_filename()

    with open(output_filename, "w", encoding="utf-8") as f:
        f.write(obfuscated_code)

    print(f"Obfuscated code saved to: {output_filename}")
    return output_filename


# --- Example Usage ---

initial = """
def get_lineup(info):
    
    consolidated_line_up = []
    if not info:
            return consolidated_line_up
    
    for pair in info:
        first, second = pair
        for person in pair:
            if person in consolidated_line_up:
                if consolidated_line_up.index(first) == len(consolidated_line_up) - 1 or consolidated_line_up[consolidated_line_up.index(first) + 1] == second:
                    continue
                else:
                    consolidated_line_up.insert(consolidated_line_up.index(first) + 1, second)
            else:
                consolidated_line_up.append(person)
    return consolidated_line_up[(idx := consolidated_line_up.index('')) + 1:] + consolidated_line_up[:idx]
        

info = [("Chris", "Darren"), ("Alice", "Bob"), ("Darren", ""), ("Bob", "Chris")]
print(get_lineup(info))

info = [("Mary", "Jason"), ("John", "Alan"), ("Jason", "George"), ("Alan", "Christie"), ("Christie", "Mary"), ("George", "")]
print(get_lineup(info))
""".strip()

# Obfuscates and writes to obfuscated-1.py, obfuscated-2.py, etc.
output_file = obfuscate_and_save(initial, iterations=2)