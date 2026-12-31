"""
CSC500 - Module 2 Portfolio Milestone
Project Initialization and Variable Setup

Implement input() statements to gather data from the user (item names, prices, and quantities). 
Assign this input to appropriately named variables. Perform at least two basic arithmetic expressions using the gathered data 
(calculates subtotals and a cart total)
Requires Python 3.14.2 or higher.
"""

import sys

# Confirm the required Python version (3.14.2+)
if sys.version_info < (3, 14, 2):
    sys.exit("This program requires Python 3.14.2 or higher.")

print(f"Online Shopping Cart (running on Python {sys.version.split()[0]})")

# --- Item 1 ---
print("\nItem 1")
item1_name = input("Enter the item name: ")
item1_price = float(input("Enter the item price: "))
item1_quantity = int(input("Enter the item quantity: "))

# --- Item 2 ---
print("\nItem 2")
item2_name = input("Enter the item name: ")
item2_price = float(input("Enter the item price: "))
item2_quantity = int(input("Enter the item quantity: "))

# --- Arithmetic expressions ---
item1_subtotal = item1_price * item1_quantity      # expression 1
item2_subtotal = item2_price * item2_quantity      # expression 2
total_quantity = item1_quantity + item2_quantity   # expression 3
cart_total = item1_subtotal + item2_subtotal       # expression 4

# --- Output ---
print("\nTOTAL COST")
print(f"{item1_name} {item1_quantity} @ ${item1_price:.2f} = ${item1_subtotal:.2f}")
print(f"{item2_name} {item2_quantity} @ ${item2_price:.2f} = ${item2_subtotal:.2f}")
print(f"Total items: {total_quantity}")
print(f"Total: ${cart_total:.2f}")
