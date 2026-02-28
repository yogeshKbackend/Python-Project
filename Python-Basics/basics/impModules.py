# modules are files containing python code.
#  They can define functions, classes and variables.
#  They can also include runnable code.
#  Grouping related code into a module makes the code easier to understand and use.
#  It also makes it more maintainable. 



# some of the built in modules are:
# 1. math: provides mathematical functions like sqrt, sin, cos, etc.
# 2. random: provides functions for generating random numbers and making random choices.
# 3. datetime: provides classes for manipulating dates and times.
# 4. os: provides functions for interacting with the operating system, such as file and directory operations.
# 5. sys: provides access to some variables used or maintained by the interpreter and to


# 1. math module
import math
print(math.sqrt(16))  # Output: 4.0
print(math.sin(math.pi / 2))  # Output: 1.0
print(math.cos(0))  # Output: 1.0
print(math.factorial(5))  # Output: 120
print(math.log(100, 10))  # Output: 2.0
print(math.pi)  # Output: 3.141592653589793


# 2. random module
import random
print(random.randint(1, 10))  # Output: a random integer between 1 and 10
print(random.choice(['apple', 'banana', 'cherry']))  # Output: a random
# choice from the list
print(random.random())  # Output: a random float between 0.0 and 1
print(random.shuffle([1, 2, 3, 4, 5]))  # Output: None (the list is shuffled in place)
print(random.sample([1, 2, 3, 4, 5], 3))  # Output: a random sample of 3 elements from the list


# 3. datetime module
import datetime
now = datetime.datetime.now()
print(now)  # Output: current date and time
today = datetime.date.today()
print(today)  # Output: current date
birthday = datetime.date(1990, 1, 1)
print(birthday)  # Output: 1990-01-01
time = datetime.time(14, 30, 0)
print(time)  # Output: 14:30:00
delta = datetime.timedelta(days=7)
print(delta)  # Output: 7 days, 0:00:00


# 4. os module
import os
print(os.getcwd())  # Output: current working directory
print(os.listdir())  # Output: list of files and directories in the current directory
os.mkdir('new_directory')  # Creates a new directory named 'new_directory'
os.rename('new_directory', 'renamed_directory')  # Renames the directory
os.rmdir('renamed_directory')  # Removes the directory


# 5. sys module
import sys
print(sys.version)  # Output: Python version
print(sys.platform)  # Output: platform identifier
print(sys.path)  # Output: list of directories where Python looks for modules
sys.exit()  # Exits the program


