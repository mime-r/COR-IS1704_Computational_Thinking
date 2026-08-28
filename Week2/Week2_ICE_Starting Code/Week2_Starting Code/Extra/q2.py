def print_square(symbol, n):
    print((symbol*n+"\n")+(symbol+" "*(n-2)+symbol+"\n")*(n-2)+(symbol*n+"\n"))

print_square('1', 10)

# Does not work when n=1