# Day 36 - Practice 1

import json

orders_json = '''
[
    {"order_id": 1, "customer": "Alex", "amount": 250, "status": "paid"},
    {"order_id": 2, "customer": "Emma", "amount": 180, "status": "unpaid"},
    {"order_id": 3, "customer": "John", "amount": 320, "status": "paid"},
    {"order_id": 4, "customer": "Sarah", "amount": 150, "status": "paid"}
]
'''

orders = json.loads(orders_json)
total = 0
paid = 0
for x in orders:
    total += x["amount"]
    if x["status"] == "paid":
        paid += x["amount"]
print("Total orders:", total)
print("Paid orders:", paid)

# Task:
# 1. Convert the JSON string into Python data.
# 2. Calculate the total amount of all orders.
# 3. Calculate the total amount of paid orders.
# 4. Print both results.

# Expected Output:
# Total orders: 900
# Paid orders: 720

# Day 36 - Practice 2

import json

orders_json = '''
[
    {"order_id": 1, "customer": "Alex", "amount": 250, "status": "paid"},
    {"order_id": 2, "customer": "Emma", "amount": 180, "status": "unpaid"},
    {"order_id": 3, "customer": "John", "amount": 320, "status": "paid"},
    {"order_id": 4, "customer": "Sarah", "amount": 150, "status": "paid"},
    {"order_id": 5, "customer": "David", "amount": 400, "status": "unpaid"}
]
'''

orders = json.loads(orders_json)
paid_customers = []
total_paid = 0
count_unpaid = 0
for x in orders:
    if x["status"] == "paid":
        paid_customers.append(x["customer"])
        total_paid += x["amount"]
    else:
        count_unpaid += 1
print("Paid customers:", ", ".join(paid_customers))
print("Total paid amount:", total_paid)
print("Unpaid orders:", count_unpaid)

# Task:
# 1. Convert the JSON string into Python data.
# 2. Find all paid orders.
# 3. Calculate the total amount of paid orders.
# 4. Count the number of unpaid orders.
# 5. Print the results.

# Expected Output:
# Paid customers: Alex, John, Sarah
# Total paid amount: 720
# Unpaid orders: 2

# Day 36 - Practice 3

import json

sales = [
    {"department": "IT", "amount": 5000},
    {"department": "HR", "amount": 3000},
    {"department": "IT", "amount": 4000},
    {"department": "Sales", "amount": 6000}
]

with open("sales.json", "w") as file:
    json.dump(sales, file, indent=4)

# Task:
# 1. Save the sales data into a JSON file named "sales.json".
# 2. Use json.dump() to write the data.
# 3. Use indent=4 to make the JSON file readable.
# 4. Open the file and check its contents.

# Expected Output in sales.json:
# [
#     {
#         "department": "IT",
#         "amount": 5000
#     },
#     ...
# ]

# Day 36 - Practice 4

import json
with open("sales.json", "r") as file:
    sales = json.load(file)

total = 0
result = {}
for x in sales:
    total += x["amount"]
    dept = x["department"]
    if dept not in result:
        result[dept] = 0
    result[dept] += x["amount"]

print("Total sales:", total)
print("Department sales:", result)

# Task:
# 1. Open "sales.json" in read mode.
# 2. Load the JSON data using json.load().
# 3. Calculate the total sales amount.
# 4. Calculate the total sales amount for each department.
# 5. Print the results.

# Expected Output:
# Total sales: 18000
# Department sales:
# IT: 9000
# HR: 3000
# Sales: 6000

# Day 36 - Test Question 1

import json

orders_json = '''
[
    {"customer": "Alex", "amount": 200, "status": "paid"},
    {"customer": "Emma", "amount": 350, "status": "unpaid"},
    {"customer": "John", "amount": 450, "status": "paid"},
    {"customer": "Sarah", "amount": 150, "status": "paid"},
    {"customer": "David", "amount": 300, "status": "unpaid"}
]
'''

orders = json.loads(orders_json)
total = 0
unpaid = 0
count_paid = 0
for x in orders:
    total += x["amount"]
    if x["status"] == "unpaid":
        unpaid += x["amount"]
    else:
        count_paid += 1
print("Total orders:", total)
print("Unpaid amount:", unpaid)
print("Paid orders:", count_paid)

# Task:
# 1. Convert the JSON string into Python data.
# 2. Calculate the total amount of all orders.
# 3. Calculate the total amount of unpaid orders.
# 4. Count the number of paid orders.

# Expected Output:
# Total orders: 1450
# Unpaid amount: 650
# Paid orders: 3


# Day 36 - Test Question 2

import json

employees_json = '''
[
    {"name": "Alex", "department": "IT", "salary": 7000},
    {"name": "Emma", "department": "HR", "salary": 5000},
    {"name": "John", "department": "IT", "salary": 6000},
    {"name": "Sarah", "department": "Sales", "salary": 5500},
    {"name": "David", "department": "HR", "salary": 4500}
]
'''

employees = json.loads(employees_json)
total = 0
result = {}
for x in employees:
    total += x["salary"]
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0
        }
    result[dept]["total"] += x["salary"]
    result[dept]["count"] += 1
print("Total salary:", total)
print("Department results:")
print(result)

# Task:
# 1. Convert the JSON string into Python data.
# 2. Calculate the total salary for all employees.
# 3. Calculate the total salary for each department.
# 4. Count the number of employees in each department.

# Expected Output:
# Total salary: 28000
# Department results:
# IT: 13000, Employees: 2
# HR: 9500, Employees: 2
# Sales: 5500, Employees: 1

# Day 36 - Test Question 3

import json

products_json = '''
[
    {"product": "Laptop", "category": "Electronics", "price": 1200, "stock": 5},
    {"product": "Mouse", "category": "Electronics", "price": 30, "stock": 20},
    {"product": "Desk", "category": "Furniture", "price": 300, "stock": 4},
    {"product": "Chair", "category": "Furniture", "price": 150, "stock": 8},
    {"product": "Monitor", "category": "Electronics", "price": 400, "stock": 3}
]
'''

products = json.loads(products_json)
total = 0
result = {}
low_stock = 0
for x in products:
    total += x["price"] * x["stock"]
    category = x["category"]
    if category not in result:
        result[category] = 0
    result[category] += x["price"] * x["stock"]
    if x["stock"] < 5:
        low_stock += 1
print("Total inventory value:", total)
print("Category values:")
print(result)
print("Low stock products:", low_stock)


# Task:
# 1. Convert the JSON string into Python data.
# 2. Calculate the total inventory value (price * stock).
# 3. Calculate the inventory value for each category.
# 4. Count the number of products with stock below 5.

# Expected Output:
# Total inventory value: 10200
# Category values:
# Electronics: 7800
# Furniture: 2400
# Low stock products: 2

# Day 36 - Test Question 4

import json

transactions_json = '''
[
    {"id": 1, "department": "IT", "amount": 500, "approved": true},
    {"id": 2, "department": "HR", "amount": 300, "approved": false},
    {"id": 3, "department": "IT", "amount": 700, "approved": true},
    {"id": 4, "department": "Sales", "amount": 400, "approved": true},
    {"id": 5, "department": "HR", "amount": 200, "approved": false}
]
'''

transactions = json.loads(transactions_json)
approved = 0
rejected = 0
approved_count = 0
for x in transactions:
    if x["approved"]:
        approved += x["amount"]
        approved_count += 1
    else:
        rejected += x["amount"]
print("Approved amount:", approved)
print("Rejected amount:", rejected)
print("Approved transactions:", approved_count)

# Task:
# 1. Convert the JSON string into Python data.
# 2. Calculate the total amount of approved transactions.
# 3. Calculate the total amount of rejected transactions.
# 4. Count the approved transactions.

# Expected Output:
# Approved amount: 1600
# Rejected amount: 500
# Approved transactions: 3

# Day 36 - Test Question 5

import json

expenses = [
    {"department": "IT", "amount": 800, "type": "software"},
    {"department": "HR", "amount": 400, "type": "training"},
    {"department": "IT", "amount": 300, "type": "equipment"},
    {"department": "Sales", "amount": 600, "type": "travel"},
    {"department": "HR", "amount": 200, "type": "supplies"}
]

with open("expenses.json", "w") as file:
    json.dump(expenses, file, indent=4)

with open("expenses.json", "r") as file:
    expenses = json.load(file)

total = 0
result = {}
for x in expenses:
    total += x["amount"]
    dept = x["department"]
    if dept not in result:
        result[dept] = 0
    result[dept] += x["amount"]
print("Total expenses:", total)
print("Department expenses:")
print(result)

# Task:
# 1. Save the expenses data into "expenses.json" using json.dump().
# 2. Use indent=4.
# 3. Read the saved file using json.load().
# 4. Calculate the total expense amount.
# 5. Calculate the total expense amount for each department.

# Expected Output:
# Total expenses: 2300
# Department expenses:
# IT: 1100
# HR: 600
# Sales: 600