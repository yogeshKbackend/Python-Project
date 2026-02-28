# Dunder Methods in Python
# Dunder methods (also known as magic methods) are special methods in Python that start and end with double underscores (e.g., __init__, __str__, __len__).
# They allow you to define custom behavior for built-in operations like printing, comparison, and arithmetic.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Dunder method to return a string representation of the object
    def __str__(self):
        return f"Person(name='{self.name}', age={self.age})"

# Dunder method to return an official string representation of the object, often used for debugging
    def __repr__(self):
        return f"Person('{self.name}', {self.age})"

# Dunder method to return the length of the object, in this case, we will return the age
    def __len__(self):
        return self.age

# Dunder method to compare two Person objects based on their age
    def __eq__(self, other):
        if isinstance(other, Person):
            return self.age == other.age
        return False

# Dunder method to compare if one Person is less than another based on their age
    def __lt__(self, other):
        if isinstance(other, Person):
            return self.age < other.age
        return NotImplemented

# Example usage of dunder methods
person1 = Person("Alice", 30)
person2 = Person("Bob", 25)

print(person1)  # Uses __str__
print(repr(person1))  # Uses __repr__
print(len(person1))  # Uses __len__
print(person1 == person2)  # Uses __eq__
print(person1 < person2)  # Uses __lt__



