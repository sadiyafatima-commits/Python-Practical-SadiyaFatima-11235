# Scientific Calculator and Logger

import math

history = []

# Custom Exception
class NegativeSqrtError(Exception):
    pass

# Calculator Function
def calculator(choice, a, b=0):

    if choice == 1:
        return a + b

    elif choice == 2:
        return a - b

    elif choice == 3:
        return a * b

    elif choice == 4:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    elif choice == 5:
        return a ** b

    elif choice == 6:
        if a < 0:
            raise NegativeSqrtError("Negative number not allowed")
        return math.sqrt(a)

    elif choice == 7:
        if a <= 0:
            raise ValueError("Log input must be positive")
        return math.log(a)

    elif choice == 8:
        return math.sin(math.radians(a))

    elif choice == 9:
        return math.cos(math.radians(a))

    else:
        raise ValueError("Invalid choice")

# Main Menu
while True:

    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Show History")
    print("11. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 11:
            print("Calculator closed.")
            break

        if choice == 10:
            print("Calculation History:", history)
            continue

        if choice < 1 or choice > 9:
            raise ValueError("Invalid menu choice")

        a = float(input("Enter first number: "))

        if choice in [1, 2, 3, 4, 5]:
            b = float(input("Enter second number: "))
        else:
            b = 0

        result = calculator(choice, a, b)

    except ZeroDivisionError as e:
        print("Error:", e)

    except NegativeSqrtError as e:
        print("Error:", e)

    except ValueError as e:
        print("Error:", e)

    except OverflowError:
        print("Error: Number is too large")

    else:
        print("Result:", result)
        history.append(result)
        print("Calculation saved successfully.")

    finally:
        print("Audit Status: Calculator operation completed.")