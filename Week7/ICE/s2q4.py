def is_pangram(sentence: str):
    letters_of_the_alphabet = list("abcdefghijklmnopqrstuvwxyz")
    for char in sentence:
        char = char.lower()
        if char in letters_of_the_alphabet:
            letters_of_the_alphabet.remove(char)
    if not letters_of_the_alphabet:
        return True
    else:
        return False

print(is_pangram("The quick brown fox jumps over the lazy cat."))
print(is_pangram("Pack my box with five dozen liquor jugs."))
print(is_pangram("The five boxing wizards jump quickly."))
print(is_pangram("Mr. Jock, TV quiz Ph.D., bags few lynx."))