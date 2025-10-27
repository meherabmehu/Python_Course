#Write a program that writes three lines of text to a file tasks.txt.


with open('tasks.txt', "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")
    f.write("Line 3\n")