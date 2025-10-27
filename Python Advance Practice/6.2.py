#Use filter() to get only even numbers from [10, 11, 12, 13, 14].

l = [10, 11, 12, 13, 14]

# Lambda to check even numbers
f = lambda x: x % 2 == 0

# Correct order: filter(function, iterable)
l1 = list(filter(f, l))

print(l1)
