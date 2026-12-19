def add(first_number, second_number):
    """Return the sum of two numbers."""
    return first_number + second_number


def subtract(first_number, second_number):
    """Return the result of subtracting the second number from the first."""
    return first_number - second_number


def multiply(first_number, second_number):
    """Return the product of two numbers."""
    return first_number * second_number


def divide(first_number, second_number):
    """Return the result of dividing the first number by the second."""
    if second_number == 0:
        raise ValueError("Cannot divide by zero.")
    return first_number / second_number


def get_number(prompt):
    """Ask the user for a number and handle invalid input."""
    while True:
        user_input = input(prompt)
        try:
            return float(user_input)
        except ValueError:
            print("Invalid number. Please enter a numeric value.")


def calculate(first_number, operator, second_number):
    """Perform one calculation using the selected operator."""
    if operator == "+":
        return add(first_number, second_number)
    if operator == "-":
        return subtract(first_number, second_number)
    if operator == "*":
        return multiply(first_number, second_number)
    if operator == "/":
        return divide(first_number, second_number)
    raise ValueError("Invalid operator.")


def display_menu():
    """Show the available calculator operations."""
    print("\nSimple Calculator")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")


def main():
    """Run the calculator menu until the user chooses to exit."""
    operations = {
        "1": "+",
        "2": "-",
        "3": "*",
        "4": "/",
    }

    while True:
        display_menu()
        choice = input("Choose an operation (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in operations:
            print("Invalid choice. Please enter a number from 1 to 5.")
            continue

        first_number = get_number("Enter the first number: ")
        second_number = get_number("Enter the second number: ")

        try:
            result = calculate(first_number, operations[choice], second_number)
            print("Result:", result)
        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
