#!/usr/bin/env python3
"""
This is a Python script that reads and analyzes a README.md file.
It demonstrates basic file reading operations in Python.
"""

# Import necessary modules
import os

# Define the file path
readme_path = 'README.md'

# Check if the file exists
if not os.path.exists(readme_path):
    print(f"Error: {readme_path} does not exist.")
    exit(1)

# Open and read the file
with open(readme_path, 'r', encoding='utf-8') as file:
    content = file.read()

# Count the number of lines
line_count = len(content.splitlines())

# Count the number of words
word_count = len(content.split())

# Print the content
print("Content of README.md:")
print(content)
print("-" * 40)

# Print the analysis
print(f"Number of lines: {line_count}")
print(f"Number of words: {word_count}")

# Additional analysis: count characters
char_count = len(content)
print(f"Number of characters: {char_count}")

print("Script execution completed.")