# Day 25 - Nested any() and all()

# Day 25 - Practice 1

departments = {
    "IT": [60000, 75000, 90000],
    "HR": [45000, 50000, 55000],
    "Finance": [70000, 80000, 95000]
}

# Using the departments dictionary above, create a list of departments that satisfy BOTH conditions:
# 1. At least one employee earns 90,000 or more.
# 2. Every employee earns at least 60,000.
#
# Expected output:
# ['IT', 'Finance']

result = []
for dept, salaries in departments.items():
    if any(salary >= 90000 for salary in salaries) and all(salary >= 60000 for salary in salaries):
        result.append(dept)

# Day 25 - Practice 2

transactions = [
    {"department": "IT", "amount": 1200, "status": "approved"},
    {"department": "IT", "amount": 800, "status": "pending"},
    {"department": "HR", "amount": 500, "status": "approved"},
    {"department": "HR", "amount": 1500, "status": "approved"},
    {"department": "Finance", "amount": 2000, "status": "approved"},
    {"department": "Finance", "amount": 300, "status": "rejected"}
]

# Create a list of departments that satisfy BOTH conditions:
# 1. At least one transaction has an amount of 1,000 or more.
# 2. All transactions have a status of "approved".
#
# Expected output:
# ['HR']

departments = set(x["department"] for x in transactions)
result = []
for dept in departments:
    if any(x["department"] == dept and x["amount"] >= 1000 for x in transactions) and all(
        x["status"] == "approved"
        for x in transactions
        if x["department"] == dept
    ):
        result.append(dept)
print(result)

# Day 25 - Practice 3

transactions = [
    {"department": "IT", "amount": 1200, "status": "approved"},
    {"department": "IT", "amount": 1100, "status": "approved"},
    {"department": "IT", "amount": 500, "status": "approved"},
    {"department": "HR", "amount": 1500, "status": "approved"},
    {"department": "HR", "amount": 700, "status": "approved"},
    {"department": "Finance", "amount": 2000, "status": "approved"},
    {"department": "Finance", "amount": 1300, "status": "rejected"}
]

# Create a dictionary containing only departments that satisfy BOTH conditions:
# 1. At least two transactions have an amount of 1,000 or more.
# 2. All transactions have a status of "approved".
#
# For each selected department, calculate:
# - approved_total: the total amount of approved transactions.
# - approved_count: the number of approved transactions.
#
# Expected output:
# {
#     "IT": {"approved_total": 2800, "approved_count": 3}
# }

departments = set(x["department"] for x in transactions)

result = {}

departments = set(x["department"] for x in transactions)
result = {}
for dept in departments:
    if sum(x["amount"] >= 1000 for x in transactions if x["department"] == dept) >= 2 and all(x["status"] == "approved" for x in transactions if x["department"] == dept):
        result[dept] = dept
for dept in result:
    result[dept] = {
        "approved_total": 0,
        "approved_count": 0
    }
    for x in transactions:
        if x["department"] == dept and x["status"] == "approved":
            result[dept]["approved_total"] += x["amount"]
            result[dept]["approved_count"] += 1
print(result)

# Day 25 - Test 1

employees = [
    {"department": "IT", "salary": 80000},
    {"department": "IT", "salary": 95000},
    {"department": "IT", "salary": 60000},
    {"department": "HR", "salary": 50000},
    {"department": "HR", "salary": 55000},
    {"department": "Finance", "salary": 90000},
    {"department": "Finance", "salary": 85000}
]

# Create a list of departments that satisfy BOTH conditions:
# 1. At least two employees earn 80,000 or more.
# 2. All employees earn at least 50,000.
#
# Expected output:
# ['IT', 'Finance']

result = []
departments = set(x["department"] for x in employees)
for dept in departments:
    if sum(x["salary"] >= 80000 for x in employees if x["department"] == dept) >= 2 and all(x["salary"] >= 50000 for x in employees if x["department"] == dept):
        result.append(dept)
print(result)

# Day 25 - Test 2

transactions = [
    {"department": "IT", "amount": 1200, "status": "approved"},
    {"department": "IT", "amount": 1500, "status": "approved"},
    {"department": "IT", "amount": 500, "status": "pending"},
    {"department": "HR", "amount": 800, "status": "approved"},
    {"department": "HR", "amount": 900, "status": "approved"},
    {"department": "Finance", "amount": 2000, "status": "approved"},
    {"department": "Finance", "amount": 300, "status": "rejected"}
]

# Create a list of departments that satisfy BOTH conditions:
# 1. At least one transaction has an amount of 1,000 or more.
# 2. All transactions have a status of "approved".
#
# Expected output:
# []

result = []
departments = set(x["department"] for x in transactions)
for dept in departments:
    if any(x["amount"] >= 1000 for x in transactions if x["department"] == dept) and all(x["status"] == "approved" for x in transactions if x["department"] == dept):
        result.append(dept)
print(result)

# Day 25 - Test 3

employees = [
    {"department": "IT", "salary": 60000},
    {"department": "IT", "salary": 75000},
    {"department": "IT", "salary": 90000},
    {"department": "HR", "salary": 45000},
    {"department": "HR", "salary": 55000},
    {"department": "Finance", "salary": 80000},
    {"department": "Finance", "salary": 95000},
    {"department": "Finance", "salary": 100000}
]

# Create a dictionary containing only departments that satisfy BOTH conditions:
# 1. At least two employees earn 80,000 or more.
# 2. All employees earn at least 60,000.
#
# For each selected department, calculate:
# - salary_total: the total salary.
# - employee_count: the number of employees.
#
# Expected output:
# {
#     "Finance": {"salary_total": 275000, "employee_count": 3}
# }

selected = []
departments = set(x["department"] for x in employees)
for dept in departments:
    if sum(x["salary"] >= 80000 for x in employees if x["department"] == dept) >= 2 and all(x["salary"] >= 60000 for x in employees if x["department"] == dept):
        selected.append(dept)
result = {}
for dept in selected:
    result[dept] = {
        "salary_total": 0,
        "employee_count": 0
    }
    for x in employees:
        if x["department"] == dept:
            result[dept]["salary_total"] += x["salary"]
            result[dept]["employee_count"] += 1
print(result)

# Day 25 - Test 4

invoices = [
    {"department": "IT", "amount": 1200, "paid": True},
    {"department": "IT", "amount": 800, "paid": True},
    {"department": "IT", "amount": 1500, "paid": False},
    {"department": "HR", "amount": 500, "paid": True},
    {"department": "HR", "amount": 700, "paid": True},
    {"department": "Finance", "amount": 2000, "paid": True},
    {"department": "Finance", "amount": 2500, "paid": True}
]

# Create a dictionary containing only departments that satisfy BOTH conditions:
# 1. At least two invoices have an amount of 1,000 or more.
# 2. All invoices are paid.
#
# For each selected department, calculate:
# - paid_total: the total amount of paid invoices.
# - paid_count: the number of paid invoices.
#
# Expected output:
# {
#     "Finance": {"paid_total": 4500, "paid_count": 2}
# }

departments = set(x["department"] for x in invoices)
selected = {}
for dept in departments:
    if sum(x["amount"] >= 1000 for x in invoices if x["department"] == dept) >= 2 and all(x["paid"] for x in invoices if x["department"] == dept):
        selected[dept] = {
            "paid_total": 0,
            "paid_count": 0
        }
for dept in selected:
    for x in invoices:
        if x["department"] == dept:
            selected[dept]["paid_total"] += x["amount"]
            selected[dept]["paid_count"] += 1
print(selected)

# Day 25 - Test 5

sales = [
    {"department": "IT", "amount": 1200, "status": "approved"},
    {"department": "IT", "amount": 1500, "status": "approved"},
    {"department": "IT", "amount": 800, "status": "approved"},
    {"department": "HR", "amount": 2000, "status": "approved"},
    {"department": "HR", "amount": 500, "status": "pending"},
    {"department": "Finance", "amount": 900, "status": "approved"},
    {"department": "Finance", "amount": 1100, "status": "approved"},
    {"department": "Finance", "amount": 1500, "status": "approved"}
]

# Create a dictionary containing only departments that satisfy ALL conditions:
# 1. At least two transactions have an amount of 1,000 or more.
# 2. At least one transaction has an amount of 1,500 or more.
# 3. All transactions have a status of "approved".
#
# For each selected department, calculate:
# - total_amount: the total amount of all transactions.
# - transaction_count: the number of transactions.
#
# Expected output:
# {
#     "IT": {"total_amount": 3500, "transaction_count": 3},
#     "Finance": {"total_amount": 3500, "transaction_count": 3}
# }

departments = set(x["department"] for x in sales)
selected = {}
for dept in departments:
    if sum(x["amount"] >= 1000 for x in sales if x["department"] == dept) >= 2 and any(x["amount"] >= 1500 for x in sales if x["department"] == dept) and all(x["status"] == "approved" for x in sales if x["department"] == dept):
        selected[dept] = {
            "total_amount": 0,
            "transaction_count": 0
        }
for dept in selected:
    for x in sales:
        if x["department"] == dept:
            selected[dept]["total_amount"] += x["amount"]
            selected[dept]["transaction_count"] += 1
print(selected)