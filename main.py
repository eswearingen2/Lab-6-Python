"""
Shopping Cart
Ethan Swearingen,
Allows the user to add and remove items to a shopping list,
All code is mine,
02/17/2026
"""
checkout = False
cart = {}
print("Enter an item, or type 'view' to see your cart, or 'checkout' to finish.")
while checkout == False:
    item = input("What would you like? ")
    if item == "view":
        if not cart:
            print("Your cart is empty.")
        else:
            print(f"-- CURRENT CART --")
            for item, amount in cart.items():
                print(f"{item}: {amount}")
        print(f"---------------\n")
    elif item == "checkout":
        checkout = True
    else:
        amount = int(input("How many? "))
        if item in cart:
            cart[item] += amount
        else:
            cart[item] = amount
            print(f"> {amount}x {item} added to cart.")
    
print(f"-- FINAL CART --")
for item, amount in cart.items():
    print(f"{item}: {amount}")
print(f"---------------\n\nThank you for shopping!")