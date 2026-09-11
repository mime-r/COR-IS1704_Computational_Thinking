books_baskets = int(input("How many books do you have in your basket? "))
inputs_strings = ""

for i in range(books_baskets):
    inputs_strings += input(f"What is the price of the book number {i + 1}? :$") + " "

inputs_tuple = tuple(float(x) for x in inputs_strings.split())

print(f"a) Total price: ${round(sum(inputs_tuple), 2)}")
print(f"b) Average price: ${round((sum(inputs_tuple)/books_baskets), 2)}")
print(f"c) Price of the least expensive book : ${round(min(inputs_tuple), 2)}")
print(f"d) Price of the most expensive book : ${round(max(inputs_tuple), 2)}")

number_of_books_under_10 = 0
for num in inputs_tuple:
    if num <= 10:
        number_of_books_under_10 += 1

print(f"e) Number of books cheaper than $10 : {number_of_books_under_10}")
print(f"f) percentage of books cheaper than $10 : {round(number_of_books_under_10/books_baskets*100, 2)}%")