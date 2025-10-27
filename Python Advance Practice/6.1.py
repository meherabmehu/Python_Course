#Use map() to convert [1, 2, 3, 4, 5] into their cubes.

l = [1, 2, 3, 4, 5]

# Lambda function to cube a number
cube = lambda x: x * x * x

# Apply the cube function to each element using map()
l1 = list(map(cube, l))

# Print the result
print(l1)
