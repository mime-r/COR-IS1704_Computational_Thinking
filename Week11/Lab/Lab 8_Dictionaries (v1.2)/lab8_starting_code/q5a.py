## Q5a Word Counts
# write your code below

def count_words_in_file(file_name):
    unique_words = {}
    all_words = []
    with open(file_name, "r") as my_file:
        for line in my_file:
            all_words = line.rstrip("\n").split()
            for word in all_words:
                word = word.lower()
                if word in unique_words.keys():
                    unique_words[word] += 1
                else:
                    unique_words[word] = 1
    return unique_words