## Q3 PART 1
# This function is for you to implement!
def calculate_salary(monthly_sales):
    
    # This variable is defined for you to use.
    BASE_SALARY = 2000.0
    
    # ################################################################################
    # Modify the code below to return the right amount of salary.
    commission_rate = 0

    if monthly_sales < 10000:
        commission_rate = 0.05
    elif 10000 <= monthly_sales < 15000:
        commission_rate = 0.1
    elif 15000 <= monthly_sales < 18000:
        commission_rate = 0.15
    elif monthly_sales >= 18000:
        commission_rate = 0.18

    
    return BASE_SALARY + monthly_sales * commission_rate
    # ################################################################################

## Q3 PART 2
# Write your code below
monthly_sales = float(input("Enter monthly sales amount ($): "))
print(f"The monthly pay for the salesperson is ${calculate_salary(monthly_sales)}")


