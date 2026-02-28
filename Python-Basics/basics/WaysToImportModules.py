# Ways to import modules in Python
# 1. Importing the entire module
import math
print(math.sqrt(16))  # Output: 4.0

# 2. Importing specific functions or classes from a module
from math import sqrt, pi
print(sqrt(16))  # Output: 4.0

# 3. Importing a module with an alias
import math as m
print(m.sqrt(16))  # Output: 4.0

# 4. Importing all functions and classes from a module (not recommended)
from math import *
print(sqrt(16))  # Output: 4.0
print(pi)  # Output: 3.141592653589793

# 5. Importing a module from a package
# Assuming we have a package named 'my_package' with a module named 'my_module' 
# from my_package import my_module
# print(my_module.some_function())  # Output: result of some_function from my_module


