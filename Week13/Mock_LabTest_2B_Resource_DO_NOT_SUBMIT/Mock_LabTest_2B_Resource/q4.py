def get_document_pair(filename):
    # Modify the code below.
    the_dict = {}
    list_of_pairs = []
    list_of_occurances = []
    
    with open(filename, 'r') as my_file:
        for line in my_file:
            document_num, words = line.rstrip("\n").split("\t")
            unique = []
            words_list = words.split(" ")
            for w in words_list:
                if w not in unique:
                    unique.append(w)
            the_dict[document_num] = unique
        
        for key, value in the_dict.items():
            for word in value:
                # count = 0
                for keyv, valuev in the_dict.items():
                    if key != keyv:
                        for wordv in valuev:
                            if word == wordv:
                                # print(key, keyv, word)
                                if [key, keyv] in list_of_pairs:
                                    list_of_occurances[list_of_pairs.index([key, keyv])] += 1
                                elif [keyv, key] in list_of_pairs:
                                    list_of_occurances[list_of_pairs.index([keyv, key])] += 1
                                else:
                                    list_of_pairs.append([key, keyv])
                                    list_of_occurances.append(0)
                                # count += 1
        constructor = []
        for element in list_of_pairs[list_of_occurances.index(max(list_of_occurances))]:
            constructor.append(element)
        constructor.append(max(list_of_occurances))
        return (tuple(constructor))
        # return (storage, most_common_occurences)

