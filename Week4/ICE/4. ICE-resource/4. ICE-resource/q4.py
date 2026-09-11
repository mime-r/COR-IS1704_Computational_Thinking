word = input("Enter a word :")
match_palindrome = word == word[::-1]

if match_palindrome:
    print(f"{word} is a palindrome.")
else:
    print(f"{word} is NOT a palindrome.")