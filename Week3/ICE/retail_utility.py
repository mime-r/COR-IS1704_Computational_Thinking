def calculate_max_quantity_and_change(unit_price: float, amount: float) -> tuple:
    max_qty = int(amount // unit_price)
    return (max_qty, amount - (max_qty*unit_price))