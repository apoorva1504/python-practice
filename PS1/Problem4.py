# Q4 Write a python program to print the contents of a directory using the os module. Search online for the function which does that.

import os

path = input("Enter directory path: ")

for name in os.listdir(path):
    print(name)