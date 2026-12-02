a_str = [[1, 2, 3, 4], ["a", "b", "c", "d"], ["e", "f", "g", "h"]]
storage = [i[0] for i in a_str]

#print(storage)

for i in range(len(a_str)-1, -1, -1):
    a_str[i][0] = storage[-(i-1)]

print(a_str)