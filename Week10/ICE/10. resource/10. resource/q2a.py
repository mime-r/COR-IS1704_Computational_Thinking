# Name: 
# Email ID:

# Write your code below:

def get_books_cheaper_than(input_file, price_limit, output_file):
    with open(input_file, "r") as first_file:
        with open(output_file, "w") as second_file:
            for line in first_file:
                name, author, price = line.rstrip("\n").split("\t")
                price = float(price[1:])
                if price <= price_limit:
                    second_file.write(f"{name}\t{author}\t${price}\n")