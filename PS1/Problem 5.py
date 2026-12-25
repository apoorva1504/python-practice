# Q5 Label the program written in problem 4 with comments.

# Import the os module so we can work with folders and files
import os

# Ask the user to type the path of the folder they want to see
path = input("Enter directory path: ")

# os.listdir() returns a list with the names of everything inside the folder
contents = os.listdir(path)

# Go through the list one item at a time
for name in contents:
    # Print each file or folder name on its own line
    print(name)