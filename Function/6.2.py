#Write a function multiply(a, b) that has a proper docstring explaining what it does. Then use help(multiply) to display the docstring.Write a function multiply(a, b) that has a proper docstring explaining what it does. Then use help(multiply) to display the docstring.

def multiply(a, b):
    """
    multiply(a, b)

    This function takes two numbers (a and b) as input 
    and returns their product.

    Parameters:
        a (int or float): The first number.
        b (int or float): The second number.

    Returns:
        int or float: The product of a and b.

    Example:
        >>> multiply(3, 4)
        12
    """
    return a * b


print (multiply(5,3))
print(multiply(2.5,4))
# Display the docstring using help()
help(multiply)



