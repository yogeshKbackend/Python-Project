# This file contains basic function definitions in Python.
# A function is a reusable block of code that performs a specific task.


# no parameters, no return value
def hello():
    print("Hello, World!")

# parameters, no return value
def add(a, b):
    print(a + b)

# parameters, return value
def multiply(a, b):
    return a * b


# default parameters
def greet(name="Guest"):
    return f"Hello, {name}!"

#multiple return values
def calculate(a, b):
    sum_result = a + b
    product_result = a * b
    return sum_result, product_result

#named parameters
def display_info(name, age):
    print(f"Name: {name}, Age: {age}")

# variable-length arguments
def sum_all(*args):
    return sum(args)

# keyword variable-length arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# lambda function
square = lambda x: x * x


# function calls
hello()  # Output: Hello, World!

add(5, 3)  # Output: 8


result = multiply(4, 6)
print("Product:", result)  # Output: Product: 24

greeting = greet("Alice")
print(greeting)  # Output: Hello, Alice!


sum_result, product_result = calculate(5, 10)
print("Sum:", sum_result)  # Output: Sum: 15

print("Product:", product_result)  # Output: Product: 50
display_info(name="Bob", age=30)  # Output: Name: Bob, Age: 30

total = sum_all(1, 2, 3, 4, 5)
print("Total:", total)  # Output: Total: 15

print_info(name="Charlie", age=25, city="New York")
# Output:
# name: Charlie 
# age: 25
# city: New York
print("Square of 5:", square(5))  # Output: Square of 5: 25












