'''
Write a program that asks the user to enter a number and handles:

ValueError if the input is not a number
ZeroDivisionError if you try to divide by zero

Create a custom exception NegativeNumberError and raise it when the user enters a negative number.
'''

# Custom Exception for negative numbers
class NegativeNumberError(Exception):
    pass

try:
    # Ask user for input
    num = int(input("Enter a number: "))

    # Raise custom exception if number is negative
    if num < 0:
        raise NegativeNumberError("Number cannot be negative")

    # Divide 45 by the given number
    result = 45 / num
    print(f"The result is {result}")

# Handle invalid inputs (like letters or symbols)
except ValueError:
    print("Error: Please provide a proper number.")

# Handle division by zero
except ZeroDivisionError:
    print("Error: Cannot divide by 0.")

# Handle custom negative number error
except NegativeNumberError as e:
    print(f"Error: {e}")
