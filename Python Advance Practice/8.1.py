#Write a function sum_all(*args) that accepts any number of integers and returns their sum.

# Function that accepts any number of arguments
def sum_all(*args):
    total = 0  # Initialize sum
    for item in args:  # Loop through each argument
        total += item  # Add it to total
    return total  # Return the sum

# Test the function
print(sum_all(1, 2, 4, 5, 7))  # Output: 19
