"""
not ( not ( a and not b ) or ( b or not a ) )

not ( not a or b or b or not a )

a and not b and not b and a

a and not b and a

a and not b
"""

test_list = [
    [True, True],
    [True, False],
    [False, True],
    [False, False]
]

def exp_1(a, b):
    return not(not(a and not b) or (b or not a))

def exp_2(a, b):
    return a and not b

for l in test_list:
    print(exp_1(l[0], l[1]), exp_2(l[0], l[1]))

    