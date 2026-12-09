# Day 37 - Exception Handling

# Day 37 - Practice 1

transactions = [
    {"id": 1, "amount": "250"},
    {"id": 2, "amount": "invalid"},
    {"id": 3, "amount": "400"},
    {"id": 4, "amount": "150"}
]

total = 0
for x in transactions:
    try:
        amount = int(x["amount"])
        total += amount
    except ValueError:
        print("Invalid amount")

print("Total:", total)

# Tasks:
# 1. Loop through the transactions.
# 2. Convert each amount into an integer.
# 3. If conversion fails, print "Invalid amount".
# 4. Calculate and print the total of valid amounts.

# Expected Output:
# Invalid amount
# Total: 800

# Day 37 - Practice 2

employees = [
    {"name": "Alex", "sales": 5000, "days": 20},
    {"name": "Emma", "sales": 3000, "days": 0},
    {"name": "John", "sales": 4200, "days": 15},
    {"name": "Lisa", "sales": 3600, "days": 18}
]

for x in employees:
    name = x["name"]
    try:
        average = x["sales"] / x["days"]
        print(f"{name}: {average}")
    except ZeroDivisionError:
        print("Cannot calculate for", name)


# Tasks:
# 1. Calculate average daily sales for each employee.
# 2. If days is 0, print "Cannot calculate for Emma".
# 3. Print the average daily sales for other employees.

# Expected Output:
# Alex: 250.0
# Cannot calculate for Emma
# John: 280.0
# Lisa: 200.0

# Day 37 - Practice 3

filename = "sales_report.txt"

try:
    with open(filename, "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found")

# Tasks:
# 1. Try to open the file in read mode.
# 2. Read and print the file contents.
# 3. If the file does not exist, catch FileNotFoundError.
# 4. Print "File not found".

# Expected Output (if file does not exist):
# File not found

# Day 37 - Practice 4

transactions = [
    {"id": 1, "amount": "500", "divisor": "2"},
    {"id": 2, "amount": "invalid", "divisor": "3"},
    {"id": 3, "amount": "300", "divisor": "0"},
    {"id": 4, "amount": "400", "divisor": "4"}
]

for x in transactions:
    try:
        amount = int(x["amount"])
        divisor = int(x["divisor"])
        result = amount / divisor
        print(f"Transaction {x['id']}: {result}")
    except ValueError:
        print("Invalid data")
    except ZeroDivisionError:
        print("Cannot divide by zero")

# Tasks:
# 1. Convert amount and divisor into integers.
# 2. Calculate amount / divisor.
# 3. Catch ValueError and print "Invalid data".
# 4. Catch ZeroDivisionError and print "Cannot divide by zero".
# 5. Print the result for valid transactions.

# Expected Output:
# Transaction 1: 250.0
# Invalid data
# Cannot divide by zero
# Transaction 4: 100.0

# Day 37 - Practice 5

payments = [
    {"id": 1, "amount": "250"},
    {"id": 2, "amount": "invalid"},
    {"id": 3, "amount": "400"}
]

for x in payments:
    try:
        amount = int(x["amount"])
    except ValueError:
        print("Invalid payment")
    else:
        print(f"Payment ID: {x['id']}, Amount: {amount}")
    finally:
        print("Payment checked")

# Tasks:
# 1. Loop through the payments.
# 2. Try to convert each amount into an integer.
# 3. If ValueError occurs, print "Invalid payment".
# 4. Use else to print "Payment ID: [id], Amount: [amount]"
#    when conversion is successful.
# 5. Use finally to print "Payment checked" for every payment.

# Expected Output:
# Payment ID: 1, Amount: 250
# Payment checked
# Invalid payment
# Payment checked
# Payment ID: 3, Amount: 400
# Payment checked

# Day 37 - Test 1

employees = [
    {"name": "Alex", "salary": "5000"},
    {"name": "Sarah", "salary": "invalid"},
    {"name": "John", "salary": "4500"},
    {"name": "Emma", "salary": "6000"}
]

total = 0
for x in employees:
    try: 
        salary = int(x["salary"])
        total += salary
    except ValueError:
        print("Invalid salary")
print(f"Total salary: {total}")

# Tasks:
# 1. Loop through all employees.
# 2. Convert each salary into an integer.
# 3. Calculate the total of valid salaries.
# 4. If conversion fails, print "Invalid salary".
# 5. Print the total salary.

# Expected Output:
# Invalid salary
# Total salary: 15500

# Day 37 - Test 2

departments = [
    {"name": "IT", "budget": "8000", "employees": "4"},
    {"name": "HR", "budget": "6000", "employees": "0"},
    {"name": "Sales", "budget": "invalid", "employees": "3"},
    {"name": "Finance", "budget": "9000", "employees": "3"}
]

for x in departments:
    try:
        average = int(x["budget"]) / int(x["employees"])
        print(f"{x['name']}: {average}")
    except ValueError:
        print("Invalid department data")
    except ZeroDivisionError:
        print("Cannot calculate average")

# Tasks:
# 1. Calculate the average budget per employee.
# 2. Catch ValueError and print "Invalid department data".
# 3. Catch ZeroDivisionError and print "Cannot calculate average".
# 4. Print the department name and average for valid departments.

# Expected Output:
# IT: 2000.0
# Cannot calculate average
# Invalid department data
# Finance: 3000.0

# Day 37 - Test 3

filename = "monthly_sales.csv"

try:
    with open(filename, "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Sales file not found")
finally:
    print("File operation completed")

# Tasks:
# 1. Try to open the file in read mode.
# 2. Read and print the file contents.
# 3. Catch FileNotFoundError.
# 4. If the file does not exist, print "Sales file not found".
# 5. Use finally to print "File operation completed".

# Expected Output (if file does not exist):
# Sales file not found
# File operation completed

# Day 37 - Test 4

orders = [
    {"id": 101, "price": "250", "quantity": "2"},
    {"id": 102, "price": "invalid", "quantity": "3"},
    {"id": 103, "price": "150", "quantity": "0"},
    {"id": 104, "price": "100", "quantity": "4"}
]

for x in orders:
    try:
        total = int(x["price"]) * int(x["quantity"])
    except ValueError:
        print("Invalid order data")
    except ZeroDivisionError:
        print("Cannot divide by 0")
    else:
        print(f"Order {x['id']}: {total}")
    finally:
        print("Order checked")

# Tasks:
# 1. Calculate the total for each order (price * quantity).
# 2. Catch ValueError and print "Invalid order data".
# 3. Catch any ZeroDivisionError if it occurs.
# 4. Use else to print the order ID and total
#    when no error occurs.
# 5. Use finally to print "Order checked" for every order.

# Expected Output:
# Order 101: 500
# Order checked
# Invalid order data
# Order checked
# Order 103: 0
# Order checked
# Order 104: 400
# Order checked

# Day 37 - Test 5

accounts = [
    {"name": "Alex", "balance": "5000", "withdrawal": "1200"},
    {"name": "Sarah", "balance": "invalid", "withdrawal": "500"},
    {"name": "John", "balance": "3000", "withdrawal": "3500"},
    {"name": "Emma", "balance": "4000", "withdrawal": "1000"}
]

for x in accounts:
    try:
        balance = int(x["balance"])
        withdrawal = int(x["withdrawal"])
        remaining = balance - withdrawal
    except ValueError:
        print("Invalid account data")
    else:
        if remaining < 0:
            print("Insufficient funds")
        else:
            print(f"{x['name']}: {remaining}")
    finally:
        print("Account checked")

# Tasks:
# 1. Convert balance and withdrawal into integers.
# 2. Calculate the remaining balance.
# 3. Catch ValueError and print "Invalid account data".
# 4. If the remaining balance is negative, print "Insufficient funds".
# 5. Use else to print the account name and remaining balance
#    if the data is valid and the remaining balance is not negative.
# 6. Use finally to print "Account checked" for every account.

# Expected Output:
# Alex: 3800
# Account checked
# Invalid account data
# Account checked
# Insufficient funds
# Account checked
# Emma: 3000
# Account checked