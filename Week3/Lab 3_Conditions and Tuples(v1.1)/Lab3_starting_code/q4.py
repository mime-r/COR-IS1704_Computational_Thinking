## Q4
# PART 1
# The following function is for you to implement.
def get_ticket_info(age):
    
    # Modify the code below to return the right value
    rate = 0
    discounted_bool = False

    if age >= 60:
        rate = 15
        discounted_bool = True
    elif 3 <= age <= 12:
        rate = 22
        discounted_bool = True
    elif age < 3:
        discounted_bool = True
    else:
        rate = 33
    
    return (rate, discounted_bool)
    
    
# ################################################################################
# The code below is to test your implementation of the function above. 
# DO NOT MODIFY THE CODE BELOW!

# The following line of code should display (33, False)
print(get_ticket_info(40))

# The following line of code should display (22, True)
print(get_ticket_info(10))


# PART 2
# Write your code below to prompt the user for age
# and print the expected output

age = int(input("How old are you? "))
rate, discounted_bool= get_ticket_info(age)
if discounted_bool == True:
    print("Congratulations! You qualify for a discount.")
print(f"You need to pay ${rate}")