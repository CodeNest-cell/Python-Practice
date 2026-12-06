# Day 23 - Data Cleaning & Filtering

# Day 23 - Practice 1

salaries = [55000, 62000, 48000, 71000, 39000]

# Write Python code to check whether at least one employee earns more than 70000.
# Store the result in a variable called result and print it.

result = any(salary > 70000 for salary in salaries)
print(result)

# Day 23 - Practice 2

amounts = [120, 250, 180, 310, 90]

# Write Python code to check whether all invoices have an amount greater than or equal to 100.

result = all(amount >= 100 for amount in amounts)
print(result)

# Day 23 - Practice 3

employees = [
    {"name": "Alice", "salary": 75000, "department": "IT"},
    {"name": "Bob", "salary": 55000, "department": "HR"},
    {"name": "Charlie", "salary": 82000, "department": "IT"},
    {"name": "David", "salary": 48000, "department": "Finance"}
]

# Whether:
# At least one employee in the IT department earns more than 70000.

result = any(employee["department"] == "IT" and employee["salary"] > 70000 for employee in employees)
print(result)

# Day 23 - Practice 4

transactions = [
    {"amount": 500, "paid": True},
    {"amount": 300, "paid": False},
    {"amount": 800, "paid": True},
    {"amount": 150, "paid": True}
]

# Check whether all transactions have been paid AND have an amount greater than 100.

result = all(transaction["paid"] and transaction["amount"] > 100 for transaction in transactions)
print(result)

# Day 23 - Practice 5

departments = {
    "IT": [75000, 82000, 69000],
    "HR": [45000, 52000, 48000],
    "Finance": [68000, 72000, 81000]
}

# Find all departments where at least one employee earns more than 80000.
# Use a for loop.
# Use any().
# Store matching department names in a list called selected.
# Print selected.

selected = []
for dept, data in departments.items():
    if any(salary > 80000 for salary in data) is True:
        selected.append(dept)
print(selected)

# Day 23 - Test 1

sales = [1200, 850, 2300, 950, 1800]

# Write Python code to check whether all sales values are greater than 800.
# Use all().
# Store the result in result.
# Print result.

result = all(sale > 800 for sale in sales)
print(result)

# Day 23 - Test 2

employees = [
    {"name": "Alice", "salary": 65000},
    {"name": "Bob", "salary": 82000},
    {"name": "Charlie", "salary": 58000},
    {"name": "David", "salary": 91000}
]

# Check whether at least one employee earns more than 90000.
# 1. Use any().
# 2. Store the result in result.
# 3. Print result.

result = any(employee["salary"] > 90000 for employee in employees)
print(result)

# Day 23 - Test 3

transactions = [
    {"department": "IT", "amount": 1200},
    {"department": "HR", "amount": 800},
    {"department": "IT", "amount": 950},
    {"department": "Finance", "amount": 1500}
]

# Check whether at least one IT transaction has an amount greater than 1000.
# 1. Use any().
# 2. Use and.
# 3. Store the result in result.
# 4. Print result.

result = any(transaction["department"] == "IT" and transaction["amount"] > 1000 for transaction in transactions)
print(result)

# Day 23 - Test 4

departments = {
    "IT": [75000, 82000, 69000],
    "HR": [45000, 52000, 48000],
    "Finance": [68000, 72000, 81000],
    "Marketing": [55000, 60000, 65000]
}

# Find all departments where every employee earns at least 50000.
# 1. Use a for loop.
# 2. Use all().
# 3. Store matching department names in selected.
# 4. Print selected.

selected = []
for dept, data in departments.items():
    if all(salary >= 50000 for salary in data) is True:
        selected.append(dept)
print(selected)

# Day 23 - Test 5

invoices = [
    {"department": "IT", "amount": 1200, "paid": True},
    {"department": "HR", "amount": 800, "paid": False},
    {"department": "IT", "amount": 1500, "paid": True},
    {"department": "Finance", "amount": 900, "paid": True},
    {"department": "HR", "amount": 1100, "paid": True}
]

# Find all departments where at least one invoice is both paid and has an amount greater than 1000.
# 1. Use a for loop.
# 2. Use any().
# 3. Use and to combine the two conditions.
# 4. Store matching department names in selected.
# 5. Print selected.

selected = []
for dept in ["IT", "HR", "Finance"]:
    if any(x["department"] == dept and x["amount"] > 1000 and x["paid"] for x in invoices):
        selected.append(dept)
print(selected)