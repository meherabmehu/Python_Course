#Write a decorator timer that calculates how long a function takes to execute. Test it with a function that sums numbers from 1 to 1,000,000.

# Import the time() function to measure execution time
from time import time

# Define a decorator function named 'timer'
def timer(func):
    # Inner function (wrapper) that actually wraps the target function
    def wrapper(n):
        t1 = time()  # Record the start time before running the function
        
        result = func(n)  # Call the original function and store its return value
        
        t2 = time()  # Record the end time after the function finishes
        
        # Print how long it took (in seconds)
        print(f"Execution time: {t2 - t1} seconds")
        
        return result  # Return the original function's result to the caller
    return wrapper  # Return the wrapper so it replaces the original function


# Apply the timer decorator to the sum_1m() function
@timer
def sum_1m(n):
    total = 0
    # Calculate the sum of numbers from 1 to n
    for i in range(1, n + 1):
        total += i
    return total  # Return the final sum


# Call the decorated function with 1,000,000 as input
a = sum_1m(1000000)

# Print the result of the summation
print(f"Sum = {a}")
