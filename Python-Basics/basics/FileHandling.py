# File Handling in Python

# 1. Opening a file
file = open('example.txt', 'r')  # Open a file in read mode
print(file)  # Output: <_io.TextIOWrapper name='example.txt' mode

# 2. Reading from a file
content = file.read()  # Read the entire content of the file
print(content)  # Output: content of the file
file.seek(0)  # Move the cursor back to the beginning of the file

# 3. Reading line by line
line = file.readline()  # Read the first line of the file
print(line)  # Output: first line of the file
lines = file.readlines()  # Read all lines of the file into a list
print(lines)  # Output: list of lines in the file


# 4. Writing to a file
file = open('example.txt', 'w')  # Open a file in write mode
file.write('Hello, World!\n')  # Write a string to the file
file.write('This is a new line.\n')  # Write another string to the file
file.close()  # Close the file


# 5. Appending to a file
file = open('example.txt', 'a')  # Open a file in append mode
file.write('This line will be appended to the file.\n')  # Append a string to the file
file.close()  # Close the file


# 6. Using with statement for file handling
with open('example.txt', 'r') as file:  # Open a file using with statement
    content = file.read()  # Read the content of the file
    print(content)  # Output: content of the file

with open('example.txt', 'w') as file:  # Open a file in write mode using with statement
    file.write('This will overwrite the existing content.\n')  # Write a string to the file


# 7. Checking if a file exists
import os
if os.path.exists('example.txt'):
    print('File exists.')
else:
    print('File does not exist.')

# 8. Deleting a file
if os.path.exists('example.txt'):
    os.remove('example.txt')  # Delete the file
    print('File deleted.')
else:
    print('File does not exist.')

# 9. Handling exceptions while working with files
try:
    file = open('non_existent_file.txt', 'r')  # Attempt to open a non-existent file
except FileNotFoundError:
    print('The file does not exist.')


# 10. Working with binary files
with open('example.bin', 'wb') as file:  # Open a binary file in write mode
    file.write(b'Hello, World!')  # Write bytes to the file
with open('example.bin', 'rb') as file:  # Open a binary file in read mode
    content = file.read()  # Read the content of the binary file
    print(content)  # Output: b'Hello, World!'


# 11. Using os module for file operations
import os
os.mkdir('new_directory')  # Create a new directory
os.rename('new_directory', 'renamed_directory')  # Rename the directory
os.rmdir('renamed_directory')  # Remove the directory

# 12. Using shutil module for file operations
import shutil
shutil.copy('example.txt', 'example_copy.txt')  # Copy a file
shutil.move('example_copy.txt', 'moved_example.txt')  # Move a file


# 13. Using pathlib module for file handling
from pathlib import Path
file_path = Path('example.txt')
if file_path.exists():
    print('File exists.')
else:
    print('File does not exist.')


# 14. Using csv module for handling CSV files
import csv
with open('example.csv', 'w', newline='') as file:  # Open a
    writer = csv.writer(file)  # Create a CSV writer object
    writer.writerow(['Name', 'Age', 'City'])  # Write a header row
    writer.writerow(['Alice', 30, 'New York'])  # Write a data row
    writer.writerow(['Bob', 25, 'Los Angeles'])  # Write another data row
with open('example.csv', 'r') as file:  # Open the CSV file in read mode
    reader = csv.reader(file)  # Create a CSV reader object
    for row in reader:
        print(row)  # Output: list of values in each row of the CSV file
    

# 15. Using json module for handling JSON files
import json
data = {'name': 'Alice', 'age': 30, 'city': 'New York'}
with open('example.json', 'w') as file:  # Open a JSON file in
    json.dump(data, file)  # Write a dictionary to the JSON file
with open('example.json', 'r') as file:  # Open the JSON file in read mode
    data = json.load(file)  # Read the content of the JSON file into a dictionary
    print(data)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York'}


# 16. Using pickle module for handling binary files
import pickle
data = {'name': 'Alice', 'age': 30, 'city': 'New York'}
with open('example.pkl', 'wb') as file:  # Open a binary file in
    pickle.dump(data, file)  # Write a dictionary to the binary file
with open('example.pkl', 'rb') as file:  # Open the binary file in
    data = pickle.load(file)  # Read the content of the binary file into a dictionary
    print(data)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York'}

# 17. Using gzip module for handling compressed files
import gzip
with gzip.open('example.txt.gz', 'wt') as file:  # Open a gzip file in write mode
    file.write('Hello, World!')  # Write a string to the gzip file
with gzip.open('example.txt.gz', 'rt') as file:  # Open the gzip file in read mode
    content = file.read()  # Read the content of the gzip file
    print(content)  # Output: Hello, World!

