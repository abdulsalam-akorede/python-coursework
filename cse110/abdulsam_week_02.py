"""
Author: Abdulsalam Akorede

Purpose: Calculate the total cost of a meal by collecting user input,
computing subtotal, sales tax, total amount, and change.

Creativity: Added a simple receipt-style display with a short message
before showing the final totals to improve user experience.
"""

print("Please enter the following information:")
print()

child_price = float(input("What is the price of a child's meal? "))
adult_price = float(input("What is the price of an adult's meal? "))

num_children = int(input("How many children are there? "))
num_adults = int(input("How many adults are there? "))

subtotal = (child_price * num_children) + (adult_price * num_adults)
print(f"\nSubtotal: ${subtotal:.2f}\n")

# Sales tax
tax_rate = float(input("What is the sales tax rate? "))
sales_tax = subtotal * (tax_rate / 100)

# Total calculation
total = subtotal + sales_tax

# Creativity: receipt-style output
print("\n-------- Receipt --------")
print(f"Sales Tax: ${sales_tax:.2f}")
print(f"Total:     ${total:.2f}")
print("-------------------------\n")

# Payment and change
payment = float(input("What is the payment amount? "))
change = payment - total

print(f"Change: ${change:.2f}")
