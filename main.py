"""
Shopping Cart
Ethan Swearingen,
Allows the user to add and remove items to a shopping list,
All code is mine,
02/17/2026
"""
checkout = False # Controls while loop
cart = {}
print("Enter an item, or type 'view' to see your cart, or 'checkout' to finish.") # Initial message
while checkout == False:
    item = input("What would you like? ") # Recieves User Input
    if item == "view":
        if not cart: # If dictionary is empty, it will let the user know
            print("Your cart is empty.")
        else:
            print(f"-- CURRENT CART --")
            for item, amount in cart.items(): # For loop to print cart in neat format
                print(f"{item}: {amount}")
        print(f"---------------\n")
    elif item == "checkout": # Ends For loop
        checkout = True
    elif item == "remove": # Allows user to remove from cart
        remove = input("What item would you like to remove? ")
        if remove in cart:
            amount = int(input("How many? "))
            if amount > cart[remove]: # Gets quanity to be removed
                print(f"Error: You only have {cart[remove]} in your cart.")
            else:
                cart[remove] -= int(amount) # Removes item and quanity
                print(f"> {amount}x {remove} removed from cart.")
                if cart[remove] <= 0:
                    del cart[remove] # If all of an item is removed it is deleted
        else:
            print("Item was not found in the cart.") # If not found it will rerun while loop
    else:
        amount = int(input("How many? ")) # Ammount to be added to cart
        if item in cart:
            cart[item] += amount # If already in cart will add more
        else:
            cart[item] = amount
            print(f"> {amount}x {item} added to cart.") # Otherwise makes a new entry
    
print(f"-- FINAL CART --") 
for item, amount in cart.items():
    print(f"{item}: {amount}") # For loop that prints dictionary
print(f"---------------\n\nThank you for shopping!")