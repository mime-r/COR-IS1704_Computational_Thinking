with open('transactions.txt', 'r') as transactions_file:
    with open('transactions_output-1.txt', 'w') as output_file:
        transaction_list = [element.rstrip("\n").split("\t") for element in transactions_file]
        for element in transaction_list:
            date, text, amount = element[0], element[1], float(element[2][1:])
            if amount > 30:
                output_file.write(f"{date}\t{text}\t${amount:.2f}\n")