import random

def scramble(word):
    if len(word) <= 1:
        return word
    
    punctuations = r"[,'!.?]"
    
    punctuation_index = {i: char for i, char in enumerate(word) if char in punctuations} # store every punctuation with corresponding index
    letters = [char for char in word if char not in punctuations] # take out punctuation
    
    if len(letters) > 3:
        middle = letters[1:-1]
        random.shuffle(middle)
        scrambled_letters = [letters[0]] + middle + [letters[-1]]
    else:
        scrambled_letters = letters
    
    final_word = []
    letter_iter = iter(scrambled_letters) # make an iterable to be able to find next item
    
    for i in range(len(word)): # put back punctuation
        if i in punctuation_index:
            final_word.append(punctuation_index[i])
        else:
            final_word.append(next(letter_iter))
            
    return "".join(final_word)


with open('talk.txt', 'r') as data:
    data_list = [line.rstrip("\n ") for line in data]
    for line in data_list:
        word_list = line.split()
        sentence_constructor = []
        for word in word_list:
            sentence_constructor.append(scramble(word))
        print(" ".join(sentence_constructor))
