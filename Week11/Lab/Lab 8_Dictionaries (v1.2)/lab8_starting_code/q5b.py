from q5a import count_words_in_file

output_dict = count_words_in_file("spam_sms.txt")

for word in output_dict.keys():
    if len(word) >= 4 and output_dict[word] > 50:
        print(f"\t{word} : {output_dict[word]}")