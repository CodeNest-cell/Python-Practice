# Day 41 - Practice 1

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

# Create an Employee object:
# name = "Alice"
# salary = 50000

# Print the employee's name.

# Try to print the employee's salary directly.
# Observe the error.

x = Employee("Alice", 50000)
print(x.name)

# Day 41 - Practice 2

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

employee = Employee("Alice", 50000)

# Print the employee's salary using the getter method.
# Expected output:
# 50000

print(employee.get_salary())