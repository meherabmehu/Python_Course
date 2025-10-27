#Use the walrus operator to read input until the user enters "quit". Print each input as it is entered.

# Keep taking input until the user types "quit"
while (text := input("Enter something: ")) != "quit":
    print(f"You entered: {text}")
