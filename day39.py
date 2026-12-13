class Employee:
    pass
employee1 = Employee()
employee2 = Employee()

class Employee:
    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary

employee1 = Employee("Alex", "Finance", 65000)

print(employee1.name)
print(employee1.department)
print(employee1.salary)


# Day 39 - Practice 1

# Create a class called Student.
# Store the following information using __init__():
# name, age, and course.

# Create one object:
# name = "Emily"
# age = 21
# course = "Accounting"

# Print the student's name, age, and course.

class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course
student1 = Student("Emily", 21, "Accounting")
print(student1.name)
print(student1.age)
print(student1.course)

# Day 39 - Practice 2

# Create a class called Product.
# Store name, price, and quantity using __init__().

# Create a method called calculate_total().
# It should calculate and print the total value:
# price * quantity

# Create this object:
# name = "Laptop"
# price = 1200
# quantity = 3

# Expected Output:
# Total value: 3600

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def calculate_total(self):
        total = self.price * self.quantity
        return total
product1 = Product("Laptop", 1200, 3)
print(product1.calculate_total())

# Day 39 - Practice 2

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def calculate_total(self):
        total = self.price * self.quantity
        return total
    def get_discounted_price(self):
        return self.calculate_total() * 0.9
product1 = Product("Laptop", 1200, 3)
print(product1.calculate_total())
print(product1.get_discounted_price())
      
    # Create __init__() with name, price, quantity.

    # Create calculate_total() method.
    # Return the total value.

    # Create get_discounted_price() method.
    # Apply a 10% discount to the total value.
    # Return the discounted total.

# Create:
# Product("Laptop", 1200, 3)

# Expected Output:
# Total value: 3600
# Discounted value: 3240

# Day 39 - Practice 3

class BankAccount:
    bank_name = "Commonwealth Bank"

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def display_info(self):
        print(f"Bank: {self.bank_name}")
        print(f"Onwer: {self.owner}")
        print(f"Balance: {self.balance}")

account1 = BankAccount("Alex", 5000)
account2 = BankAccount("Sarah", 8000)

account1.display_info()
account2.display_info()

    # Create a method called display_info().
    # Print bank_name, owner, and balance.

# Create two objects:
# account1 = BankAccount("Alex", 5000)
# account2 = BankAccount("Sarah", 8000)

# Call display_info() for both objects.

# Expected Output:
# Bank: Commonwealth Bank
# Owner: Alex
# Balance: 5000
#
# Bank: Commonwealth Bank
# Owner: Sarah
# Balance: 8000

# Day 39 - Practice 4

class Employee:
    company = "ABC Ltd"
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def increase_salary(self):
        self.salary += 5000
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Company: {self.company}")
        print(f"Salary: {self.salary}")
employee1 = Employee("Alex", 60000)
employee2 = Employee("Sarah", 70000)
employee1.increase_salary()
employee1.display_info()
employee2.display_info()

    # Create a method called increase_salary().
    # Add 5000 to the employee's salary.

    # Create a method called display_info().
    # Print employee name, company, and salary.

# Create two employees:
# employee1 = Employee("Alex", 60000)
# employee2 = Employee("Sarah", 70000)

# Increase employee1's salary.
# Display both employees' information.

# Expected Output:
# Name: Alex
# Company: ABC Ltd
# Salary: 65000
#
# Name: Sarah
# Company: ABC Ltd
# Salary: 70000

# Day 39 - Practice 5

class BankAccount:
    bank_name = "ABC Bank"

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, x):
        self.balance += x
    def withdraw(self, x):
        if x > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= x
    def display_balance(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
account1 = BankAccount("Alex", 1000)
account1.deposit(500)
account1.withdraw(300)
account1.display_balance()

    # Create a deposit() method.
    # Add the given amount to the balance.

    # Create a withdraw() method.
    # Subtract the given amount from the balance.
    # If the withdrawal amount exceeds the balance,
    # print "Insufficient funds."

    # Create a display_balance() method.
    # Print the owner's name and current balance.

# Create:
# account1 = BankAccount("Alex", 1000)

# Deposit 500.
# Withdraw 300.
# Display the balance.

# Expected Output:
# Owner: Alex
# Balance: 1200

# Day 39 - Test 1

class Book:
    category = "Education"
    def __init__(self, title, price):
        self.title = title
        self.price = price
    def apply_discount(self):
        self.price *= 0.8
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Category: {self.category}")
        print(f"Price: {self.price}")
book1 = Book("Python Basics", 50)
book2 = Book("Data Analysis", 80)
book1.apply_discount()
book1.display_info()
book2.display_info()

    # Create a method called apply_discount().
    # Reduce the book's price by 20%.
    # Modify the object's actual price.

    # Create a method called display_info().
    # Print title, category, and price.

# Create two objects:
# book1 = Book("Python Basics", 50)
# book2 = Book("Data Analysis", 80)

# Apply the discount only to book1.
# Display information for both books.

# Expected Output:
# Title: Python Basics
# Category: Education
# Price: 40.0
#
# Title: Data Analysis
# Category: Education
# Price: 80

# Day 39 - Test 2

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, x):
        self.balance += x
    def withdraw(self, x):
        if x > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= x
    def display_balance(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
account = BankAccount("Emily", 2000)
account.deposit(500)
account.withdraw(800)
account.withdraw(3000)
account.display_balance()

    # Create a deposit(amount) method.
    # Add the amount to the balance.

    # Create a withdraw(amount) method.
    # If amount is greater than balance:
    # Print "Insufficient funds".
    # Otherwise, subtract the amount from balance.

    # Create a display_balance() method.
    # Print the owner's name and current balance.

# Create:
# account = BankAccount("Emily", 2000)

# Deposit 500.
# Withdraw 800.
# Withdraw 3000.
# Display the final balance.

# Expected Output:
# Insufficient funds
# Owner: Emily
# Balance: 1700

# Day 39 - Test 3

class Employee:
    company = "ABC Ltd"
    bonus = 1000
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def add_bonus(self):
        self.salary += self.bonus
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Company: {self.company}")
        print(f"Salary: {self.salary}")
employee1 = Employee("Alex", 50000)
employee2 = Employee("Sarah", 60000)
Employee.bonus = 2000
employee1.add_bonus()
employee1.display_info()
employee2.display_info()

    # Create a method called add_bonus().
    # Add the class bonus to the employee's salary.
    # Modify the employee's actual salary.

    # Create a method called display_info().
    # Print name, company, and salary.

# Create two employees:
# employee1 = Employee("Alex", 50000)
# employee2 = Employee("Sarah", 60000)

# Change the class bonus to 2000.
# Add the bonus to employee1 only.
# Display both employees' information.

# Expected Output:
# Name: Alex
# Company: ABC Ltd
# Salary: 52000
#
# Name: Sarah
# Company: ABC Ltd
# Salary: 60000

# Day 39 - Test 4

class ShoppingCart:
    def __init__(self, owner):
        self.owner = owner
        self.items = []
    def add_item(self, name, price):
        self.items.append({"name": name, "price": price})
    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["price"]
        return total
    def display_cart(self):
        print(f"Owner: {self.owner}")
        names = []
        for item in self.items:
            names.append(item["name"])
        print(f"Items: {', '.join(names)}")
        print(f"Total: {self.calculate_total()}")
cart = ShoppingCart("Emily")
cart.add_item("Laptop", 1200)
cart.add_item("Mouse", 50)
cart.add_item("Keyboard", 100)
cart.display_cart()

    # Create an add_item(name, price) method.
    # Add a dictionary containing name and price
    # to the items list.

    # Create a calculate_total() method.
    # Calculate and return the total price of all items.

    # Create a display_cart() method.
    # Print the owner's name, item names,
    # and the total price.

# Create:
# cart = ShoppingCart("Emily")

# Add these items:
# Laptop, 1200
# Mouse, 50
# Keyboard, 100

# Display the shopping cart.

# Expected Output:
# Owner: Emily
# Items: Laptop, Mouse, Keyboard
# Total: 1350

# Day 39 - Test 5

class ExpenseTracker:
    def __init__(self, owner):
        self.owner = owner
        self.expenses = []
    def add_expense(self, category, amount):
        self.expenses.append({"category": category, "amount": amount})
    def calculate_total(self):
        total = 0
        for x in self.expenses:
            total += x["amount"]
        return total
    def display_expenses(self):
        print(f"Owner: {self.owner}")
        categories = []
        for x in self.expenses:
            categories.append(x["category"])
        print(f"Categories: {', '.join(categories)}")
        print(f"Total expenses: {self.calculate_total()}")
tracker = ExpenseTracker("Alex")
tracker.add_expense("Food", 150)
tracker.add_expense("Transport", 80)
tracker.add_expense("Shopping", 200)
tracker.display_expenses()

    # Create an add_expense(category, amount) method.
    # Add a dictionary containing category and amount
    # to the expenses list.

    # Create a calculate_total() method.
    # Return the sum of all expense amounts.

    # Create a display_expenses() method.
    # Print the owner's name.
    # Print all expense categories.
    # Print the total expenses.


# Create:
# tracker = ExpenseTracker("Alex")

# Add:
# Food, 150
# Transport, 80
# Shopping, 200

# Display the expenses.

# Expected Output:
# Owner: Alex
# Categories: Food, Transport, Shopping
# Total expenses: 430