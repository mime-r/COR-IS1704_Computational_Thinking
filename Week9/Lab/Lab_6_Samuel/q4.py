sum = 0
cart = []
anything_left = input("Do you have any item left in your shopping cart? Please enter Y or N: ")

while anything_left != "N":
    name = input("Please enter the name of the item :")
    price = float(input("Please enter the price of the item: $"))
    qty = int(input("Please enter the quantity of the item :"))
    cart.append((name, price, qty))

    anything_left = input("\nDo you have any item left in your shopping cart? Please enter Y or N: ")
    

if anything_left == "N": # Make sure input is either Y or N
    if len(cart) > 0: # Make sure cart isn't empty
        print("\n You've entered the following items:")
        for item in cart:
            name, price, qty = item
            print(f"\t{name}\t${price}\t{qty}")
            sum += price * qty
        print(f"\nTotal price: ${sum}")