'''
Write a function print_details(**kwargs) that prints key-value pairs passed as arguments, for example:
   print_details(name="Alice", age=25, city="Delhi")
   # Output:
   # name: Alice
   # age: 25
   # city: Delhi
'''
# Function that accepts any number of keyword arguments
def print_details(**kwargs):
    # kwargs is a dictionary containing all key-value pairs
    for key, value in kwargs.items():  # Loop through each key-value pair
        print(f"{key}: {value}")       # Print in the format key: value

# Test the function
print_details(name="Alice", age=25, city="Delhi")

# Output:
   # name: Alice
   # age: 25
   # city: Delhi
  
