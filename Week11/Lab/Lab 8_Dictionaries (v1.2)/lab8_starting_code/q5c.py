from q5a import count_words_in_file

output_dict = count_words_in_file("spam_sms.txt")
converted = [(key, value) for (key, value) in output_dict.items()]

def get_second(stuff):
    return stuff[1]

top_ten = sorted(converted, key=get_second, reverse=True)[:10]

print(top_ten)