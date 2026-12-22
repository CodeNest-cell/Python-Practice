# Topic: Encapsulation – Properties and Getters/Setters

# Day 42 - Practice 1
#
# Task:
# Create a BankAccount class with the following requirements:
#
# 1. The constructor should accept owner and balance.
# 2. Store balance as a private attribute (__balance).
# 3. Create a getter using @property to return the balance.
# 4. Create a setter using @balance.setter:
#    - Allow the balance to be updated only if the new value is >= 0.
#    - If the value is negative, print:
#      "Balance cannot be negative."
#    - Keep the previous balance.
# 5. Create a method called display_info() that prints
#    the owner's name and balance.
#
# Create a BankAccount object:
# owner = "Alice"
# balance = 1000
#
# Display the account information.
#
# Update the balance to 1500.
# Print the updated balance.
#
# Try to update the balance to -500.
# Print the balance again.
#
# Expected Output:
# Owner: Alice
# Balance: $1000
# Balance: $1500
# Balance cannot be negative.
# Balance: $1500

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, new_balance):
        if new_balance >= 0:
            self.__balance = new_balance
        else:
            print("Balance cannot be negative.")
    def display_info(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: ${self.balance}")

x = BankAccount("Alice", 1000)
x.display_info()
x.balance = 1500
print(f"Balance: ${x.balance}")
x.balance = -500
print(f"Balance: ${x.balance}")

# Day 42 - Practice 2
#
# Task:
# Create a Product class with the following requirements:
#
# 1. The constructor should accept name and price.
# 2. Store price as a private attribute (__price).
# 3. Create a getter using @property to return the price.
# 4. Create a setter using @price.setter:
#    - Allow the price to be updated only if it is >= 0.
#    - If the price is negative, print:
#      "Price cannot be negative."
# 5. Create a method called display_info() that prints
#    the product name and price.
#
# Create a Product object:
# name = "Laptop"
# price = 1200
#
# Display the product information.
#
# Update the price to 1500.
# Print the updated price.
#
# Try to update the price to -200.
# Print the price again.
#
# Expected Output:
# Product: Laptop
# Price: $1200
# Price: $1500
# Price cannot be negative.
# Price: $1500

class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self, new_price):
        if new_price >= 0:
            self.__price = new_price
        else:
            print("Price cannot be negative.")
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Price: ${self.price}")

x = Product("Laptop", 1200)
x.display_info()
x.price = 1500
print(f"Price: ${x.price}")
x.price = -200
print(f"Price: ${x.price}")