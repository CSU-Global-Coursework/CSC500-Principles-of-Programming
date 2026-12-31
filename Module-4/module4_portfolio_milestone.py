"""
CSC500 - Module 4 Portfolio Milestone
Online Shopping Cart 

Builds the ItemToPurchase class with attributes (name, price, quantity) and lets the user enter multiple items 
(looping) until a "sentinel value" ("quit") is entered, then prints the total cost.
"""

SENTINEL = "quit"


class ItemToPurchase:
    """Represents a single item a customer wants to purchase."""

    def __init__(self, item_name="none", item_price=0.0, item_quantity=0):
        # Default constructor values: "none", 0.0, 0
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity

    def get_item_cost(self):
        """Return price x quantity for this item."""
        return self.item_price * self.item_quantity

    def print_item_cost(self):
        """Print e.g. 'Bottled juice 10 @ $1.0 = $10.0'."""
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} "
              f"= ${self.get_item_cost()}")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid price (for example 5.50).")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def main():
    cart = []  # list of ItemToPurchase objects
    item_number = 1

    print(f'Enter your items. Type "{SENTINEL}" as the item name to finish.')

    # Sentinel-controlled loop: repeat until the user types "quit"
    while True:
        print(f"\nItem {item_number}")
        name = input("Enter the item name: ").strip()
        if name.lower() == SENTINEL:
            break

        price = read_float("Enter the item price: ")
        quantity = read_int("Enter the item quantity: ")

        cart.append(ItemToPurchase(name, price, quantity))
        item_number += 1

    # Output the total cost
    print("\nTOTAL COST")
    total = 0.0
    for item in cart:
        item.print_item_cost()
        total += item.get_item_cost()
    print(f"\nTotal: ${total}")


if __name__ == "__main__":
    main()
