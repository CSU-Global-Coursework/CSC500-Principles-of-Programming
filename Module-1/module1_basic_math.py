"""
CSC500 - Module 1 Critical Thinking Assignment
Basic Mathematical Operations

Prompts the user for two numbers and displays the results of
addition, subtraction, multiplication, and division.
"""


def get_number(prompt):
    """Ask the user for a number until a valid one is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That is not a valid number. Please try again.")


def main():
    print("=== Basic Arithmetic Calculator ===")

    # Input
    num1 = get_number("Enter the first number (num1): ")
    num2 = get_number("Enter the second number (num2): ")

    # Calculations
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2

    # Output
    print("\n--- Results ---")
    print(f"Addition:       {num1} + {num2} = {addition}")
    print(f"Subtraction:    {num1} - {num2} = {subtraction}")
    print(f"Multiplication: {num1} x {num2} = {multiplication}")

    # Division by zero is undefined, so check before dividing
    if num2 != 0:
        division = num1 / num2
        print(f"Division:       {num1} / {num2} = {division}")
    else:
        print("Division:       Cannot divide by zero.")


if __name__ == "__main__":
    main()
