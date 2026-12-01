def get_document_pair(filename):
    the_dict = {}
    with open(filename, 'r') as my_file:
        for line in my_file:
            document_num, words = line.rstrip("\n").split("\t")
            unique = []
            for w in words.split():
                if w not in unique:
                    unique.append(w)
            the_dict[document_num] = unique

    keys = list(the_dict.keys())
    best = None
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):   # each pair once, no self-pairs
            counter = 0
            for word in the_dict[keys[i]]:
                if word in the_dict[keys[j]]:
                    counter += 1
            if best is None or counter > best[2]:
                best = (keys[i], keys[j], counter)
    return best