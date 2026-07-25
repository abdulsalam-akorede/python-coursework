"""
Author: Abdulsalam Akorede
W05 Project Milestone: Shopping Cart

Creativity:
This program includes input validation for empty carts and uses separate lists
for items and prices to ensure accurate removal and total price calculation.
"""


cart = []
prices = []
items = ""
item_price = ""
options = ["1. Add item","2. View cart", "3. Remove item", "4. Compute total", "5. Quit" ]
print("Welcome to the Shopping Cart Program! ")


while True:
    print("\nPlease select one of the following:")
    for option in options:
         print(option)


    action = input("Please enter an action: ")


    if action == "1":
       items = input("What item would you like to add? ")
       item_price = float(input(f"What is the price of the {items}? "))
       cart.append(items)
       prices.append(item_price)
       print(f"{items} has been added to the cart")

    
    elif action == "2":
       if len(cart) == 0:
           print("Your cart is empty.")
       else:
            print("The contents of the shopping cart are: ")
            for i in range(len(cart)):
                print(f"{i +1}. {cart[i]} - ${prices[i]:.2f}")

    elif action == "3":
        if len(cart) == 0:
            print("Your cart is empty. Nothing to remove.")
        else:
            print("The contents of the shopping cart are: ")
            for i in range(len(cart)):
                print(f"{i +1}. {cart[i]} - ${prices[i]:.2f}")
      
            item = int(input("Which item would you like to remove? "))
            
            index = item - 1

            if 0 <= index < len(cart):
                removed_item = cart.pop(index)
                prices.pop(index)
                print(f"'{removed_item}' has been removed.")

            else:
                print("Invalid item number.")

    elif action == "4":
        total= sum(prices)
        print(f"The total price of the items in the shopping cart is ${total:.2f}")

          
    elif action == "5":
       print("Thank you. Goodbye.")
       break

    else:
       print("Invalid option. Please try again.")
       





