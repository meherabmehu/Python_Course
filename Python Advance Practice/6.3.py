#Use reduce() from functools to find the product of all elements in [1, 2, 3, 4].

from functools import reduce

l = [1, 2, 3, 4]

# Lambda function to multiply two numbers
product = lambda a, b: a * b

# Use reduce to calculate the product of all numbers
result = reduce(product, l)

print(result)
