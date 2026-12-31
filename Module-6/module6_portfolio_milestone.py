"""
CSC500 - Module 6 Portfolio Milestone
Online Shopping Cart - Part 2 

Creates ShoppingCart class that manages ItemToPurchase objects

Implement a function named print_menu(ShoppingCart) with menu options (a,r,c,i,o,q) that allows the user to 
interact with their cart via the console. The menu should loop continuously until the user selects q.
"""


class ItemToPurchase:
    """Represents a single item a customer wants to purchase."""

    def __init__(self, item_name="none", item_price=0.0, item_quantity=0,
                 item_description="none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def get_item_cost(self):
        """Return price x quantity."""
        return self.item_price * self.item_quantity

    def print_item_cost(self):
        """Print e.g. 'Bottled Juice 10 @ $1.00 = $10.00'."""
        print(f"{self.item_name} {self.item_quantity} @ "
              f"${self.item_price:.2f} = ${self.get_item_cost():.2f}")

    def print_item_description(self):
        """Print e.g. 'Bottled juice: mango, 12 oz.'."""
        print(f"{self.item_name}: {self.item_description}")


class ShoppingCart:
    """Holds a customer's items and calculates totals."""

    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []  # list of ItemToPurchase objects

    def _find_item(self, item_name):
        """Return the item with a matching name (case-insensitive) or None."""
        for item in self.cart_items:
            if item.item_name.lower() == item_name.lower():
                return item
        return None

    def add_item(self, item):
        """Add an ItemToPurchase object to the cart."""
        self.cart_items.append(item)

    def remove_item(self, item_name):
        """Remove an item by name, or report that it was not found."""
        item = self._find_item(item_name)
        if item is None:
            print("Item not found in cart. Nothing removed.")
        else:
            self.cart_items.remove(item)

    def modify_item(self, item):
        """Update an existing item using the values of a temporary item.

        Only attributes that differ from the defaults are changed.
        """
        existing = self._find_item(item.item_name)
        if existing is None:
            print("Item not found in cart. Nothing modified.")
            return
        if item.item_description != "none":
            existing.item_description = item.item_description
        if item.item_price != 0.0:
            existing.item_price = item.item_price
        if item.item_quantity != 0:
            existing.item_quantity = item.item_quantity

    def get_num_items_in_cart(self):
        """Return the total quantity of all items."""
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        """Return the total cost of all items."""
        return sum(item.get_item_cost() for item in self.cart_items)

    def print_total(self):
        """Print every item with its cost, plus the cart total."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
            return
        print(f"Number of Items: {self.get_num_items_in_cart()}\n")
        for item in self.cart_items:
            item.print_item_cost()
        print(f"\nTotal: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):
        """Print the description of every item."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("\nItem Descriptions")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
            return
        for item in self.cart_items:
            item.print_item_description()


# ---------- input helpers ----------

def read_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Price cannot be negative.")
        except ValueError:
            print("Please enter a valid price (for example 5.50).")


def read_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("Quantity cannot be negative.")
        except ValueError:
            print("Please enter a whole number.")


# ---------- menu ----------

MENU = """
MENU
a - Add item to cart
r - Remove item from cart
c - Change item quantity
i - Output items' descriptions
o - Output shopping cart
q - Quit
"""


def print_menu(cart):
    """Show the menu and process commands until the user enters 'q'."""
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip().lower()

        # Re-prompt on invalid input
        while choice not in ("a", "r", "c", "i", "o", "q"):
            choice = input("Invalid option. Choose an option: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        elif choice == "a":
            print("\nADD ITEM TO CART")
            name = input("Enter the item name:\n").strip()
            description = input("Enter the item description:\n").strip()
            price = read_float("Enter the item price:\n")
            quantity = read_int("Enter the item quantity:\n")
            cart.add_item(ItemToPurchase(name, price, quantity, description))

        elif choice == "r":
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove:\n").strip()
            cart.remove_item(name)

        elif choice == "c":
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name:\n").strip()
            new_quantity = read_int("Enter the new quantity:\n")
            # Temporary object carries the new quantity to modify_item()
            temp_item = ItemToPurchase(item_name=name,
                                       item_quantity=new_quantity)
            cart.modify_item(temp_item)

        elif choice == "i":
            print("\nOUTPUT ITEMS' DESCRIPTIONS")
            cart.print_descriptions()

        elif choice == "o":
            print("\nOUTPUT SHOPPING CART")
            cart.print_total()


def main():
    customer_name = input("Enter customer's name:\n").strip()
    current_date = input("Enter today's date:\n").strip()
    print(f"\nCustomer name: {customer_name}")
    print(f"Today's date: {current_date}")

    cart = ShoppingCart(customer_name, current_date)
    print_menu(cart)


if __name__ == "__main__":
    main()
