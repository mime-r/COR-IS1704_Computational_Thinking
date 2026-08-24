# Q1
def q1():
    num = list(input("Give a 5 digit number: "))
    sum = 0
    for element in num:
        sum += int(element)
    print(sum)

def q1b():
    number = int(input("Input a 5-digit number: "))
    tenthousandth = number // 10000
    thousandth = number % 10000 // 1000
    hundredth = number % 1000 // 100
    tens = number % 100 // 10
    ones = number % 10 // 1
    sum = tenthousandth+thousandth+hundredth+tens+ones
    print("Sum is: " + str(sum))


# Q2
def q2():
    _time = int(input("Enter time in seconds: "))
    print(f"{_time} seconds is {int(_time/60/60):02d}:{int(_time/60%60):02d}:{int(_time%60):02d} (HH:MM:SS)")


# Q3
def q3():
    print('N\tN^2\tN^3')
    [print(f'{i}\t{i**2}\t{i**3}') for i in range(11)]

q1b()