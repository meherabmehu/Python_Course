#-4Create a small program where invalid user input raises a custom exception, logs the error, and continues execution instead of crashing.


# Define a custom exception for invalid input
class InvalidInputError(Exception):
    """Custom exception for invalid input"""
    pass

# Loop indefinitely until the user types "quit"
while True:
    try:
        # Ask for user input
        user_input = input("Enter a positive number (or 'quit' to exit): ")
        
        # Check if the user wants to quit
        if user_input.lower() == "quit":
            break
        
        # Try converting input to an integer
        num = int(user_input)
        
        # Raise custom exception if the number is not positive
        if num <= 0:
            raise InvalidInputError("Number must be positive")
        
        # Print valid input
        print(f"You entered: {num}")
    
    # Handle non-integer input
    except ValueError:
        print("Error: Not a valid number")
    
    # Handle negative or zero input
    except InvalidInputError as e:
        print(f"Error: {e}")

