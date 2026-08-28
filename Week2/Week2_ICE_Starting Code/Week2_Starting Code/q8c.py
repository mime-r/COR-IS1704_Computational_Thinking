# ################################################################################
# This function is for you to implement!
def calculate_tax_3(income):
    """
    This function assumes that the income is between $0 and $40,000.
    """
    
    # Modify the code below to return the right amount of tax.
    
    return (max(0.0, min(income, 30000)-20000))*0.02 + (max(0.0, income-30000))*0.035



# ################################################################################

# Call the function above to test whether it works.
print(calculate_tax_3(25000.0))
print(calculate_tax_3(10000.0))
print(calculate_tax_3(35000.0))

# ################################################################################
