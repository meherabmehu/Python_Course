#Write a recursive function fibonacci(n) that prints the first n Fibonacci numbers.

def fibonacci(n, a=0, b=1, count=0):
    """
    Print the first n Fibonacci numbers using recursion.
    """
    if count < n:
        print(a, end=" ")
        fibonacci(n, b, a + b, count + 1)

# Example:
fibonacci(10)   # prints first 10 Fibonacci numbers
