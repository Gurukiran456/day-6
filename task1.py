#!/usr/bin/env python3
"""
Script to demonstrate append mode ("a") vs write mode ("w")
This script saves user input to journal.txt using append mode
so each run adds to the file rather than overwriting it.
"""

name = input("Enter your name: ")
goal = input("Enter your Daily Goal: ")

# Use append mode ("a") to add to the file without overwriting
with open("journal.txt", "a") as file:
    file.write(f"Name: {name}, Goal: {goal}\n")

print(f"Your goal has been saved to journal.txt!")
