#Write a function safe_divide(a, b) that returns the result of a / b, but returns "Cannot divide by zero" if b is 0.

def safe_divide(a, b):
    """
    Return a / b, but handle division by zero.
    """
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Example:
print(safe_divide(10, 2))  # 5.0
print(safe_divide(10, 0))  # Cannot divide by zero
