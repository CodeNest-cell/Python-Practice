# Day 24 - Practice 1

transactions = [
    {"department": "IT", "amount": 2500, "status": "approved"},
    {"department": "HR", "amount": 3000, "status": "rejected"},
    {"department": "IT", "amount": 1000, "status": "approved"},
    {"department": "Finance", "amount": 3500, "status": "approved"},
    {"department": "HR", "amount": 2800, "status": "approved"}
]

# Given the following data, find all departments that have at least one 
# transaction with an amount greater than 2,000 and a status of "approved".

selected = []
for dept in ["IT", "HR", "Finance"]:
    if any(x["department"] == dept and x["amount"] > 2000 and x["status"] == "approved" for x in transactions):
        selected.append(dept)
print(selected)

# Day 24 - Practice 2

transactions = [
    {"department": "IT", "amount": 1500},
    {"department": "IT", "amount": 2000},
    {"department": "HR", "amount": 1200},
    {"department": "HR", "amount": 800},
    {"department": "Finance", "amount": 3000},
    {"department": "Finance", "amount": 2500}
]

# Find all departments where every transaction has an amount greater than 1,000.

departments = set(x["department"] for x in transactions)
selected = []
for dept in departments:
    if all(x["amount"] > 1000 for x in transactions if x["department"] == dept):
        selected.append(dept)
print(selected)

# Day 24 - Practice 3

transactions = [
    {"department": "IT", "amount": 2500},
    {"department": "IT", "amount": 800},
    {"department": "HR", "amount": 3000},
    {"department": "HR", "amount": 400},
    {"department": "Finance", "amount": 1500},
    {"department": "Finance", "amount": 700}
]

# Find departments where:
# - At least one transaction is greater than 2,000.
# - Every transaction is greater than 500.
# Use both any() and all().

departments = set(x["department"] for x in transactions)
selected = []
for dept in departments:
    if any(
        x["amount"] > 2000 for x in transactions if x["department"] == dept
    ) and all(
        x["amount"] > 500 for x in transactions if x["department"] == dept
    ):
        selected.append(dept)
print(selected)

# Day 24 - Practice 4

transactions = [
    {"department": "IT", "amount": 2500, "status": "approved"},
    {"department": "IT", "amount": 300, "status": "rejected"},
    {"department": "IT", "amount": 800, "status": "approved"},
    {"department": "HR", "amount": 3000, "status": "approved"},
    {"department": "HR", "amount": 400, "status": "approved"},
    {"department": "Finance", "amount": 2500, "status": "approved"},
    {"department": "Finance", "amount": 700, "status": "approved"}
]

# Find departments that satisfy BOTH conditions:
# 1. At least one transaction has "status": "approved" and an amount greater than 2,000.
# 2. Every approved transaction has an amount greater than 500.

departments = set(x["department"] for x in transactions)
selected = []
for dept in departments:
    if any(
        x["status"] == "approved" and x["amount"] > 2000 for x in transactions if x["department"] == dept
    ) and all(
        x["amount"] > 500 for x in transactions if x["department"] == dept and x["status"] == "approved"
    ):
        selected.append(dept)
print(selected)

# Day 24 - Test 1

transactions = [
    {"department": "IT", "amount": 4000, "status": "paid"},
    {"department": "IT", "amount": 1500, "status": "paid"},
    {"department": "HR", "amount": 5000, "status": "paid"},
    {"department": "HR", "amount": 800, "status": "paid"},
    {"department": "Finance", "amount": 2000, "status": "paid"},
    {"department": "Finance", "amount": 1500, "status": "paid"},
    {"department": "Sales", "amount": 4500, "status": "unpaid"}
]

# Find all departments where:
# - At least one transaction is "paid" and has an amount greater than 3,000.
# - Every "paid" transaction has an amount greater than 1,000.

departments = set(x["department"] for x in transactions)
selected = []
for dept in departments:
    if any(
        x["status"] == "paid" and x["amount"] > 3000 for x in transactions if x["department"] == dept
    ) and all(
        x["amount"] > 1000 for x in transactions if x["department"] == dept and x["status"] == "paid"
    ):
        selected.append(dept)
print(selected)

# Day 24 - Test 2

transactions = [
    {"department": "IT", "amount": 3000, "status": "approved"},
    {"department": "IT", "amount": 2500, "status": "approved"},
    {"department": "IT", "amount": 1000, "status": "rejected"},
    {"department": "HR", "amount": 4000, "status": "approved"},
    {"department": "HR", "amount": 500, "status": "approved"},
    {"department": "Finance", "amount": 3500, "status": "approved"},
    {"department": "Finance", "amount": 2000, "status": "rejected"},
    {"department": "Finance", "amount": 2500, "status": "approved"}
]

# Find departments where:
# 1. At least two transactions have a status of "approved".
# 2. The total amount of approved transactions is greater than 5,000.

departments = set(x["department"] for x in transactions)
result = {}
for dept in departments:
    result[dept] = {
        "total": 0,
        "count": 0
    }
    for x in transactions:
        if x["department"] == dept and x["status"] == "approved":
            result[dept]["total"] += x["amount"]
            result[dept]["count"] += 1
selected = []
for dept in departments:
    if result[dept]["count"] >= 2 and result[dept]["total"] > 5000:
        selected.append(dept)
print(selected)

# Day 24 - Test 3

transactions = [
    {"department": "IT", "amount": 3000, "status": "approved"},
    {"department": "IT", "amount": 2500, "status": "approved"},
    {"department": "HR", "amount": 4500, "status": "approved"},
    {"department": "HR", "amount": 1000, "status": "approved"},
    {"department": "Finance", "amount": 5000, "status": "approved"},
    {"department": "Finance", "amount": 3500, "status": "approved"},
    {"department": "Sales", "amount": 1500, "status": "approved"}
]

# Find departments where:
# 1. The average amount of approved transactions is greater than 2,000.
# 2. At least one approved transaction has an amount greater than 4,000.

departments = set(x["department"] for x in transactions)
result = {}
for dept in departments:
    result[dept] = {
        "approved_total": 0,
        "approved_count": 0,
    }
    for x in transactions:
        if x["department"] == dept and x["status"] == "approved":
            result[dept]["approved_total"] += x["amount"]
            result[dept]["approved_count"] += 1
    result[dept]["approved_average"] = result[dept]["approved_total"] / result[dept]["approved_count"]
selected = []
for dept in departments:
    if result[dept]["approved_average"] > 2000 and any(
        x["department"] == dept
        and x["status"] == "approved"
        and x["amount"] > 4000
        for x in transactions
    ):
        selected.append(dept)

# Day 24 - Test 4

transactions = [
    {"department": "IT", "amount": 3000, "status": "paid"},
    {"department": "IT", "amount": 2500, "status": "paid"},
    {"department": "HR", "amount": 4000, "status": "paid"},
    {"department": "HR", "amount": 1500, "status": "paid"},
    {"department": "Finance", "amount": 6000, "status": "paid"},
    {"department": "Finance", "amount": 500, "status": "paid"},
    {"department": "Sales", "amount": 7000, "status": "unpaid"}
]

# Find departments where:
# 1. The total amount of "paid" transactions is greater than 5,000.
# 2. Every "paid" transaction has an amount greater than 1,000.

departments = set(x["department"] for x in transactions)
result = {}
for dept in departments:
    result[dept] = 0
    for x in transactions:
        if x["department"] == dept and x["status"] == "paid":
            result[dept] += x["amount"]
selected = []
for dept in departments:
    if result[dept] > 5000 and all(
        x["amount"] > 1000
        for x in transactions
        if x["department"] == dept
        and x["status"] == "paid"
    ):
        selected.append(dept)
print(selected)

# Day 24 - Test 5

transactions = [
    {"department": "IT", "amount": 3000, "status": "approved"},
    {"department": "IT", "amount": 2500, "status": "approved"},
    {"department": "IT", "amount": 6000, "status": "approved"},
    {"department": "HR", "amount": 3000, "status": "approved"},
    {"department": "HR", "amount": 2500, "status": "approved"},
    {"department": "Finance", "amount": 4500, "status": "approved"},
    {"department": "Finance", "amount": 3500, "status": "approved"},
    {"department": "Sales", "amount": 1000, "status": "approved"}
]

# Find departments where:
# 1. The average amount of "approved" transactions is greater than 2,000.
# 2. At least 2 approved transactions exist.
# 3. No approved transaction has an amount greater than 5,000.

departments = set(x["department"] for x in transactions)
result = {}
for dept in departments:
    result[dept] = {
        "approved_total": 0,
        "approved_count": 0
    }
    for x in transactions:
        if x["department"] == dept and x["status"] == "approved":
            result[dept]["approved_total"] += x["amount"]
            result[dept]["approved_count"] += 1
    result[dept]["approved_average"] = result[dept]["approved_total"] / result[dept]["approved_count"]
selected = []
for dept in departments:
    if result[dept]["approved_average"] > 2000 and result[dept]["approved_count"] >= 2 and all(x["amount"] <= 5000 for x in transactions if x["department"] == dept and x["status"] == "approved"):
        selected.append(dept)
print(selected)