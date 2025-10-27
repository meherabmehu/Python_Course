#Take a user input string and check if it is a palindrome (same forwards and backwards).

str1= "level"

if (str1==str1[::-1]):
    print("This is palindrome")
else:
    print("This is not palindrome")