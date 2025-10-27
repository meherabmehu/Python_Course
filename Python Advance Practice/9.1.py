#Combine a decorator with *args and **kwargs support so it can wrap any function regardless of its parameters.

# Define a decorator that can wrap any function with any arguments
def my_decorator(func):
    # The wrapper function takes any number of positional (*args) and keyword (**kwargs) arguments
    def wrapper(*args, **kwargs):
        # Print the function name and the arguments it was called with
        print(f"Calling function {func.__name__} with arguments {args} and {kwargs}")
        
        # Call the original function with the same arguments and store the result
        result = func(*args, **kwargs)
        
        # Print the result returned by the function
        print(f"Function {func.__name__} returned {result}")
        
        # Return the result to the caller
        return result
    
    # Return the wrapper function so it replaces the original function
    return wrapper

# Apply the decorator to the function 'greet'
@my_decorator
def greet(name, greeting="Hello"):
    # Function that returns a greeting message
    return f"{greeting}, {name}!"

# Call the decorated function with one positional argument
print(greet("Meherab"))  
# Output:
# Calling function greet with arguments ('Meherab',) and {}
# Function greet returned Hello, Meherab!
# Hello, Meherab!

# Call the decorated function with a positional and keyword argument
print(greet("Alice", greeting="Hi"))
# Output:
# Calling function greet with arguments ('Alice',) and {'greeting': 'Hi'}
# Function greet returned Hi, Alice!
# Hi, Alice!

