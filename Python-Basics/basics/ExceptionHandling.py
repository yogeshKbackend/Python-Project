# Exception Handling in Python



# noraml try-except block
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result:", result)
except:
    print("An error occurred. Please check your input and try again.")


# try-except with specific exception
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result:", result)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")


# try-except-else block
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")
else:
    print("Result:", result)



# try-except-finally block
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")
else:
    print("Result:", result)
finally:
    print("This block will always execute, regardless of exceptions.")


# raising exceptions
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

try:
    result = divide(10, 0)
    print("Result:", result)
except ValueError as e:
    print("Error:", e)




# custom exception
class NegativeNumberError(Exception):
    pass    

def check_positive(number):
    if number < 0:
        raise NegativeNumberError("Negative numbers are not allowed.")
    return number

try:
    num = int(input("Enter a positive number: "))
    check_positive(num)
    print("You entered:", num)
except NegativeNumberError as e:
    print("Error:", e)  
except ValueError:
    print("Error: Invalid input. Please enter a numeric value.")





