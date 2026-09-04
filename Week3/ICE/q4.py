def calculate_income_tax(income: float) -> float:
    if income <= 20000:
        return 0.0
    elif income <= 30000:
        return 0.02 * (income - 20000)
    elif income <= 40000:
        return 200 + 0.035 * (income - 30000)
    elif income <= 80000:
        return 550 + 0.07 * (income - 40000)
    elif income <= 120000:
        return 3350 + 0.115 * (income - 80000)
    elif income <= 160000:
        return 7950 + 0.15 * (income - 120000)
    elif income <= 200000:
        return 13950 + 0.18 * (income - 160000)
    elif income <= 240000:
        return 21150 + 0.19 * (income - 200000)
    elif income <= 280000:
        return 28750 + 0.195 * (income - 240000)
    elif income <= 320000:
        return 36550 + 0.20 * (income - 280000)
    elif income > 320000:
        return 44550 + 0.22 * (income - 320000)
    else:
        return 0.0
    
    

income = float(input("Enter your annual taxable income: "))
tax = calculate_income_tax(income)
print(f"Your total tax is ${tax}")