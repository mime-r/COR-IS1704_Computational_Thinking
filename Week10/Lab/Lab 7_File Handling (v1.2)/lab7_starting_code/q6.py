import re

def extract_functions(python_filename, output_filename):
    with open(python_filename, 'r') as python_file:
        with open(output_filename, 'w') as output_file:
            raw_python_file = ''.join([line for line in python_file]) # Extract all content in one gigantic string
            func_names, func_docstrings = re.findall(r"def (.*?):", raw_python_file), re.findall(r'"""(.*?)"""', raw_python_file, flags=re.DOTALL) # include \n lines
            # clean up docstrings:
            func_docstrings = [element.strip("\n ") for element in func_docstrings]
            
            for index, (func, docstring) in enumerate(zip(func_names, func_docstrings)):
                # we assume that each function corresponds with each docstring
                split_doctring = docstring.split("\n")
                output_file.write(f"{index + 1}. {func}\n")
                for line in split_doctring:
                    output_file.write(f"\t{line.strip(" ")}\n")
                output_file.write(f"\n")
                    

extract_functions("example_python_file.py", "output_file_q6.txt")