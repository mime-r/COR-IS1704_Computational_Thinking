with open('transactions.txt', 'r') as transactions_file:
    with open('transactions_output-2.txt', 'w') as output_file:
        date_list, data_list = [], []
        
        transaction_list = [element.rstrip("\n").split("\t") for element in transactions_file]
        for element in transaction_list:
            
            date, text, amount = element[0], element[1], float(element[2][1:])
            day, month, year = [n for n in date.split("-")]
            
            combine_month_year = f"{month}-{year}"
            if not combine_month_year in date_list:
                date_list.append(combine_month_year)
                data_list.append([(text, amount)])
            else:
                data_list[date_list.index(combine_month_year)].append((text, amount))
        
        for index, date in enumerate(date_list):
            total_amt = sum([element[1] for element in data_list[index]])
            output_file.write(f"{date}: total transaction amount is ${total_amt}\n")
            for transaction in data_list[index]:
                text, amount = transaction
                output_file.write(f"\t{text}\t${amount:.2f}\n")
            output_file.write("\n")