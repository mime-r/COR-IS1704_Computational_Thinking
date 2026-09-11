word = input("Enter a word :")
match_palindrome = word == word[::-1]

print(f"{word} is a palindrome." if match_palindrome else f"{word} is NOT a palindrome.")
