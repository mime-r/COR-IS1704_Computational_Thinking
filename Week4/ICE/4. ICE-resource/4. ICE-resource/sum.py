def compute_sum(m: int, n: int):
    sum_of_range = 0
    for i in range (m, n + 1):
        sum_of_range += i
    return sum_of_range

my_sum = compute_sum(4, 10)
print("The sum is " + str(my_sum))