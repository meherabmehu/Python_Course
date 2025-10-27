#Write a program that reads a file and creates another file with all words converted to uppercase.

# Program to read a file and write its uppercase version to another file

# Open the source file in read mode
with open("input.txt", "r") as infile:
    content = infile.read()  # Read the entire file content

# Convert all text to uppercase
upper_content = content.upper()

# Write the uppercase text to a new file
with open("output_uppercase.txt", "w") as outfile:
    outfile.write(upper_content)

print("✅ File converted to uppercase and saved as 'output_uppercase.txt'")


