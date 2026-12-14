# Day 40 - Practice 1

# Create a parent class called Product.
# Its constructor should receive name and price.
# Store both values as instance attributes.

# Create a child class called Electronics.
# Electronics should inherit from Product.

# Add a method called display_info() to Electronics.
# It should print the product name and price.

# Create two Electronics objects:
# Laptop, 1500
# Monitor, 400

# Display information for both objects.

# Expected Output:
# Product: Laptop, Price: 1500
# Product: Monitor, Price: 400

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Electronics(Product):
    def display_info(self):
        print(f"Product: {self.name}, Price: {self.price}")

electronics1 = Electronics("Laptop", 1500)
electronics2 = Electronics("Monitor", 400)

electronics1.display_info()
electronics2.display_info()

# Day 40 - Practice 2

# Create a parent class called Employee.
# Its constructor should receive name and salary.

# Create a child class called Manager.
# Manager should inherit from Employee.

# Use super() to initialize name and salary.
# Add an additional instance attribute called department.

# Create a Manager object:
# Name: Alice
# Salary: 75000
# Department: Finance

# Print all three attributes.

# Expected Output:
# Name: Alice
# Salary: 75000
# Department: Finance

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
    def display_info(self):
        print(f"Name: {self.name}\nSalary: {self.salary}\nDepartment: {self.department}")
manager = Manager("Alice", 75000, "Finance")
manager.display_info()

# Day 40 - Practice 3

# Create a parent class called BankAccount.
# Its constructor should receive owner and balance.

# Add a method called display_balance().
# It should print the owner's name and balance.

# Create a child class called SavingsAccount.
# SavingsAccount should inherit from BankAccount.

# Override the display_balance() method.
# Print the owner's name, balance, and account type.
# The account type should be "Savings Account".

# Create an object:
# Owner: Alice
# Balance: 5000

# Call display_balance().

# Expected Output:
# Owner: Alice
# Balance: 5000
# Account Type: Savings Account

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def display_balance(self):
        print(f"Owner: {self.owner}\nBalance: {self.balance}")
class SavingsAccount(BankAccount):
    def display_balance(self):
        print(f"Owner: {self.owner}\nBalance: {self.balance}\nAccount Type: Savings Account")
savingsaccount1 = SavingsAccount("Alice", 5000)
savingsaccount1.display_balance()

# Day 40 - Practice 4

# Create a parent class called Employee.
# Its constructor should receive name.
# Add a method called display_role().
# It should print: Employee: [name]

# Create a child class called Manager.
# Override display_role().
# It should print: Manager: [name]

# Create another child class called Accountant.
# Override display_role().
# It should print: Accountant: [name]

# Create these objects:
# Manager: Alice
# Accountant: Bob
# Employee: Charlie

# Call display_role() for all three objects.

# Expected Output:
# Manager: Alice
# Accountant: Bob
# Employee: Charlie

class Employee:
    def __init__(self, name):
        self.name = name
    def display_role(self):
        print(f"Employee: {self.name}")
class Manager(Employee):
    def display_role(self):
        print(f"Manager: {self.name}")
class Accountant(Employee):
    def display_role(self):
        print(f"Accountant: {self.name}")
manager = Manager("Alice")
accountant = Accountant("Bob")
employee = Employee("Charlie")
manager.display_role()
accountant.display_role()
employee.display_role()

# Day 40 - Practice 5

# Create a parent class called Transaction.
# Its constructor should receive category and amount.
# Store both as instance attributes.

# Add a method called display_info().
# It should print the category and amount.

# Create a child class called Expense.
# Expense should inherit from Transaction.

# Its constructor should receive category, amount, and date.
# Use super() to initialize category and amount.
# Store date as an additional instance attribute.

# Override display_info().
# Print category, amount, and date.

# Create an Expense object:
# Category: Food
# Amount: 45
# Date: 2026-12-14

# Call display_info().

# Expected Output:
# Category: Food
# Amount: 45
# Date: 2026-12-14

class Transaction:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount
    def display_info(self):
        print(f"Category: {self.category}\nAmount: {self.amount}")
class Expense(Transaction):
    def __init__(self, category, amount, date):
        super().__init__(category, amount)
        self.date = date
    def display_info(self):
        print(f"Category: {self.category}\nAmount: {self.amount}\nDate: {self.date}")
expense = Expense("Food", 45, "2026-12-14")
expense.display_info()

# Day 40 - Test 1

# Create a parent class called Vehicle.
# Its constructor should receive brand and year.
# Store both as instance attributes.

# Create a child class called Car.
# Car should inherit from Vehicle.

# Its constructor should receive brand, year, and model.
# Use super() to initialize brand and year.
# Store model as an additional instance attribute.

# Add a method called display_info().
# Print brand, year, and model.

# Create a Car object:
# Brand: Toyota
# Year: 2024
# Model: Corolla

# Call display_info().

# Expected Output:
# Brand: Toyota
# Year: 2024
# Model: Corolla

class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
class Car(Vehicle):
    def __init__(self, brand, year, model):
        super().__init__(brand, year)
        self.model = model
    def display_info(self):
        print(f"Brand: {self.brand}\nYear: {self.year}\nModel: {self.model}")
car = Car("Toyota", 2024, "Corolla")
car.display_info()

# Day 40 - Test 2

# Create a parent class called Employee.
# Its constructor should receive name and salary.

# Add a method called calculate_bonus().
# It should return 5% of the salary.

# Create a child class called Manager.
# Override calculate_bonus().
# Managers should receive 10% of the salary.

# Create these objects:
# Employee: Alice, 60000
# Manager: Bob, 80000

# Print the bonus for each object.

# Expected Output:
# Alice's bonus: 3000.0
# Bob's bonus: 8000.0

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def calculate_bonus(self):
        return self.salary * 0.05
class Manager(Employee):
    def calculate_bonus(self):
        return self.salary * 0.1
employee = Employee("Alice", 60000)
manager = Manager("Bob", 80000)
print(employee.calculate_bonus())
print(manager.calculate_bonus())

# Day 40 - Test 3

# Create a parent class called Printable.
# Add a method called print_document().
# It should print: Printing document...

# Create another parent class called Scannable.
# Add a method called scan_document().
# It should print: Scanning document...

# Create a child class called MultiFunctionPrinter.
# It should inherit from both Printable and Scannable.

# Create a MultiFunctionPrinter object.
# Call both methods.

# Expected Output:
# Printing document...
# Scanning document...

class Printable:
    def print_document(self):
        print("Printing document...")

class Scannable:
    def scan_document(self):
        print("Scanning document...")

class MultiFunctionPrinter(Printable, Scannable):
    pass

a = MultiFunctionPrinter()
a.print_document()
a.scan_document()

# Day 40 - Test 4

# Create a parent class called Account.
# Its constructor should receive owner and balance.
# Store both as instance attributes.

# Add a method called display_info().
# It should print the owner's name and balance.

# Create a child class called BusinessAccount.
# BusinessAccount should inherit from Account.

# Its constructor should receive owner, balance, and transactions.
# Use super() to initialize owner and balance.
# Store transactions as an instance attribute.

# Override display_info().
# Calculate the total of all transactions.
# Print owner, balance, and total transactions.

# Create this object:
# Owner: Alice
# Balance: 5000
# Transactions: [200, 350, 150]

# Call display_info().

# Expected Output:
# Owner: Alice
# Balance: 5000
# Total Transactions: 700

class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def display_info(self):
        print(f"Owner: {self.owner}\nBalance: {self.balance}")

class BusinessAccount(Account):
    def __init__(self, owner, balance, transactions):
        super().__init__(owner, balance)
        self.transactions = transactions
    def display_info(self):
        print(f"Owner: {self.owner}\nBalance: {self.balance}\nTotal Transactions: {sum(self.transactions)}")

a = BusinessAccount("Alice", 5000, [200, 350, 150])
a.display_info()

# Day 40 - Test 5

# Create a parent class called Product.
# Its constructor should receive name and price.
# Store both as instance attributes.

# Add a method called calculate_discount().
# It should return 5% of the price.

# Create a child class called PremiumProduct.
# It should inherit from Product.

# Its constructor should receive name, price, and discount_rate.
# Use super() to initialize name and price.
# Store discount_rate as an instance attribute.

# Override calculate_discount().
# Calculate the discount using discount_rate.

# Add a method called display_info().
# Print the product name, original price, and discount amount.

# Create this object:
# Name: Laptop
# Price: 2000
# Discount Rate: 15% (0.15)

# Call display_info().

# Expected Output:
# Product: Laptop
# Original Price: 2000
# Discount: 300.0

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def calculate_discount(self):
        return self.price * 0.05

class PremiumProduct(Product):
    def __init__(self, name, price, discount_rate):
        super().__init__(name, price)
        self.discount_rate = discount_rate
    def calculate_discount(self):
        return self.price * self.discount_rate
    def display_info(self):
        discount = self.calculate_discount()
        print(f"Product: {self.name}\nOriginal Price: {self.price}\nDiscount: {discount}")
a = PremiumProduct("Laptop", 2000, 0.15)
a.display_info()