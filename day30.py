# Day 30 - Practice 1 

transactions = [
    {"department": "Finance", "amount": 500, "status": "Approved"},
    {"department": "IT", "amount": 1200, "status": "Approved"},
    {"department": "HR", "amount": 300, "status": "Pending"},
    {"department": "Finance", "amount": 700, "status": "Approved"},
    {"department": "IT", "amount": 800, "status": "Pending"},
    {"department": "HR", "amount": 400, "status": "Approved"},
    {"department": "Finance", "amount": 900, "status": "Pending"}
]

# Task:
# 1. Calculate the total approved amount for each department.
# 2. Calculate the number of approved transactions for each department.
# 3. Calculate the average approved amount for each department.
# 4. Display only departments with an average approved amount above 500.

# Expected output:
# Finance: Total = 1200, Count = 2, Average = 600
# IT: Total = 1200, Count = 1, Average = 1200

result = {}
for x in transactions:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0
        }
    if x["status"] == "Approved":
        result[dept]["total"] += x["amount"]
        result[dept]["count"] += 1
for dept in result:
    result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
for x in result:
    if result[x]["average"] > 500:
        print(x, result[x])

# Day 30 - Practice 2

employees = [
    {"name": "Alice", "department": "IT", "salary": 75000},
    {"name": "Bob", "department": "Finance", "salary": 68000},
    {"name": "Charlie", "department": "IT", "salary": 85000},
    {"name": "David", "department": "HR", "salary": 55000},
    {"name": "Emma", "department": "Finance", "salary": 72000},
    {"name": "Frank", "department": "HR", "salary": 60000},
    {"name": "Grace", "department": "IT", "salary": 95000}
]

# Task:
# 1. Calculate the total salary for each department.
# 2. Calculate the average salary for each department.
# 3. Find the highest salary in each department.
# 4. Display departments with an average salary above 70000.

# Expected output:
# IT: Total = 255000, Average = 85000, Highest = 95000
# Finance: Total = 140000, Average = 70000, Highest = 72000

result = {}
for x in employees:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    result[dept]["total"] += x["salary"]
    result[dept]["count"] += 1
    if x["salary"] > result[dept]["highest"]:
        result[dept]["highest"] = x["salary"]
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["average"] > 70000:
        print(x, result[x]["total"], result[x]["average"], result[x]["highest"])

# Day 30 - Practice 3

sales = [
    {"employee": "Alice", "department": "IT", "sales": 12000},
    {"employee": "Bob", "department": "Finance", "sales": 9000},
    {"employee": "Charlie", "department": "IT", "sales": 15000},
    {"employee": "David", "department": "HR", "sales": 7000},
    {"employee": "Emma", "department": "Finance", "sales": 11000},
    {"employee": "Frank", "department": "HR", "sales": 8000},
    {"employee": "Grace", "department": "IT", "sales": 18000},
    {"employee": "Henry", "department": "Finance", "sales": 13000}
]

# Task:
# 1. Calculate the total sales for each department.
# 2. Calculate the number of employees in each department.
# 3. Calculate the average sales per employee.
# 4. Find the highest individual sales in each department.
# 5. Display departments with average sales above 11000.
# 6. Sort the displayed departments by average sales in descending order.

# Expected output:
# IT: Total = 45000, Count = 3, Average = 15000, Highest = 18000

# Day 30 - Practice 3

result = {}
for x in sales:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    result[dept]["total"] += x["sales"]
    result[dept]["count"] += 1
    if x["sales"] > result[dept]["highest"]:
        result[dept]["highest"] = x["sales"]
selected = []
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["average"] > 11000:
        selected.append(x)
ordered = sorted(selected, key=lambda x: result[x]["average"], reverse=True)
for x in ordered:
    print(x, result[x]["total"], result[x]["count"], result[x]["average"], result[x]["highest"])

# Day 30 - Practice 4

orders = [
    {"department": "IT", "amount": 1500, "status": "Completed"},
    {"department": "Finance", "amount": 2200, "status": "Completed"},
    {"department": "IT", "amount": 3000, "status": "Pending"},
    {"department": "HR", "amount": 800, "status": "Completed"},
    {"department": "Finance", "amount": 1800, "status": "Completed"},
    {"department": "HR", "amount": 1200, "status": "Completed"},
    {"department": "IT", "amount": 2500, "status": "Completed"},
    {"department": "Finance", "amount": 3000, "status": "Pending"},
    {"department": "HR", "amount": 2000, "status": "Completed"},
    {"department": "IT", "amount": 4000, "status": "Completed"}
]

# Task:
# 1. Calculate the total completed order amount for each department.
# 2. Calculate the number of completed orders for each department.
# 3. Calculate the average completed order amount for each department.
# 4. Find the highest completed order amount in each department.
# 5. Display departments with total completed orders above 4000.
# 6. Sort the displayed departments by total completed order amount in descending order.
# 7. Display the department name, total, count, average, and highest amount.

# Expected output:
# IT: Total = 8000, Count = 3, Average = 2666.67, Highest = 4000    

result = {}
for x in orders:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    if x["status"] == "Completed":
        result[dept]["total"] += x["amount"]
        result[dept]["count"] += 1
        if x["amount"] > result[dept]["highest"]:
            result[dept]["highest"] = x["amount"]
selected = []
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["total"] > 4000:
        selected.append(x)
ordered = sorted(selected, key=lambda x: result[x]["total"], reverse=True)
for x in ordered:
    print(x, result[x]["total"], result[x]["count"], result[x]["average"], result[x]["highest"])

# Day 30 - Test Question 1

transactions = [
    {"department": "IT", "amount": 1200, "status": "Approved"},
    {"department": "Finance", "amount": 800, "status": "Approved"},
    {"department": "IT", "amount": 1800, "status": "Pending"},
    {"department": "HR", "amount": 600, "status": "Approved"},
    {"department": "Finance", "amount": 1400, "status": "Approved"},
    {"department": "IT", "amount": 2000, "status": "Approved"},
    {"department": "HR", "amount": 900, "status": "Pending"},
    {"department": "Finance", "amount": 1000, "status": "Approved"}
]

# Task:
# 1. Calculate the total approved amount for each department.
# 2. Calculate the number of approved transactions.
# 3. Calculate the average approved amount.
# 4. Find the highest approved transaction amount.
# 5. Display only departments with a total approved amount above 2000.
# 6. Sort the displayed departments by total amount in descending order.

# Expected output:
# Finance: Total = 3200, Count = 3, Average = 1066.67, Highest = 1400
# IT: Total = 3200, Count = 2, Average = 1600, Highest = 2000

result = {}
for x in transactions:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    if x["status"] == "Approved":
        result[dept]["total"] += x["amount"]
        result[dept]["count"] += 1
        if x["amount"] > result[dept]["highest"]:
            result[dept]["highest"] = x["amount"]
selected = []
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["total"] > 2000:
        selected.append(x)
ordered = sorted(selected, key=lambda x: -result[x]["total"])
for x in ordered:
    print(x, result[x]["total"], result[x]["count"], result[x]["average"], result[x]["highest"])

# Day 30 - Test Question 2

employees = [
    {"name": "Alice", "department": "IT", "salary": 85000},
    {"name": "Bob", "department": "Finance", "salary": 72000},
    {"name": "Charlie", "department": "IT", "salary": 95000},
    {"name": "David", "department": "HR", "salary": 58000},
    {"name": "Emma", "department": "Finance", "salary": 78000},
    {"name": "Frank", "department": "HR", "salary": 65000},
    {"name": "Grace", "department": "IT", "salary": 105000},
    {"name": "Henry", "department": "Finance", "salary": 88000}
]

# Task:
# 1. Calculate the total salary for each department.
# 2. Calculate the average salary for each department.
# 3. Find the highest salary in each department.
# 4. Display departments with an average salary above 75000.
# 5. Sort the displayed departments by average salary in descending order.

# Expected output:
# IT: Total = 285000, Average = 95000, Highest = 105000
# Finance: Total = 238000, Average = 79333.33, Highest = 88000

result = {}
for x in employees:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    result[dept]["total"] += x["salary"]
    result[dept]["count"] += 1
    if x["salary"] > result[dept]["highest"]:
        result[dept]["highest"] = x["salary"]
selected = []
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["average"] > 75000:
        selected.append(x)
ordered = sorted(selected, key=lambda x: -result[x]["average"])
for x in ordered:
    print(x, result[x]["total"], result[x]["average"], result[x]["highest"])

# Day 30 - Test Question 3

sales = [
    {"employee": "Alice", "department": "IT", "sales": 12000, "status": "Completed"},
    {"employee": "Bob", "department": "Finance", "sales": 9000, "status": "Completed"},
    {"employee": "Charlie", "department": "IT", "sales": 18000, "status": "Pending"},
    {"employee": "David", "department": "HR", "sales": 7000, "status": "Completed"},
    {"employee": "Emma", "department": "Finance", "sales": 15000, "status": "Completed"},
    {"employee": "Frank", "department": "HR", "sales": 11000, "status": "Completed"},
    {"employee": "Grace", "department": "IT", "sales": 20000, "status": "Completed"},
    {"employee": "Henry", "department": "Finance", "sales": 13000, "status": "Pending"},
    {"employee": "Ivy", "department": "HR", "sales": 14000, "status": "Completed"}
]

# Task:
# 1. Calculate the total completed sales for each department.
# 2. Calculate the number of completed sales transactions.
# 3. Calculate the average completed sales.
# 4. Find the highest completed sales amount.
# 5. Display departments with total completed sales above 20000.
# 6. Sort the displayed departments by highest sales amount in descending order.

# Expected output:
# IT: Total = 32000, Count = 2, Average = 16000, Highest = 20000
# Finance: Total = 24000, Count = 2, Average = 12000, Highest = 15000
# HR: Total = 32000, Count = 3, Average = 10666.67, Highest = 14000

result = {}
for x in sales:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    if x["status"] == "Completed":
        result[dept]["total"] += x["sales"]
        result[dept]["count"] += 1
        if x["sales"] > result[dept]["highest"]:
            result[dept]["highest"] = x["sales"]
selected = []
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["total"] > 20000:
        selected.append(x)
ordered = sorted(selected, key=lambda x: -result[x]["highest"])
for x in ordered:
    print(x, result[x]["total"], result[x]["count"], result[x]["average"], result[x]["highest"])

# Day 30 - Test Question 4

orders = [
    {"department": "IT", "amount": 1500, "status": "Completed"},
    {"department": "Finance", "amount": 2500, "status": "Completed"},
    {"department": "IT", "amount": 3000, "status": "Cancelled"},
    {"department": "HR", "amount": 900, "status": "Completed"},
    {"department": "Finance", "amount": 1800, "status": "Completed"},
    {"department": "HR", "amount": 1600, "status": "Completed"},
    {"department": "IT", "amount": 4000, "status": "Completed"},
    {"department": "Finance", "amount": 3500, "status": "Pending"},
    {"department": "HR", "amount": 2200, "status": "Completed"},
    {"department": "IT", "amount": 2500, "status": "Completed"}
]

# Task:
# 1. Calculate the total completed order amount for each department.
# 2. Calculate the number of completed orders.
# 3. Calculate the average completed order amount.
# 4. Find the highest completed order amount.
# 5. Display departments with an average completed order amount above 1500.
# 6. Sort the displayed departments by average amount in descending order.
# 7. Print all calculated information.

# Expected output:
# IT: Total = 8000, Count = 3, Average = 2666.67, Highest = 4000
# Finance: Total = 4300, Count = 2, Average = 2150, Highest = 2500
# HR: Total = 4700, Count = 2, Average = 1566.6666666666667, Highest = 2200

result = {}
for x in orders:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    if x["status"] == "Completed":
        result[dept]["total"] += x["amount"]
        result[dept]["count"] += 1
        if x["amount"] > result[dept]["highest"]:
            result[dept]["highest"] = x["amount"]
selected = []
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["average"] > 1500:
        selected.append(x)
ordered = sorted(selected, key=lambda x: -result[x]["average"])
for x in ordered:
    print(x, result[x]["total"], result[x]["count"], result[x]["average"], result[x]["highest"])

# Day 30 - Test Question 5

transactions = [
    {"department": "IT", "amount": 4200, "status": "Approved"},
    {"department": "HR", "amount": 1800, "status": "Approved"},
    {"department": "Finance", "amount": 3500, "status": "Rejected"},
    {"department": "IT", "amount": 2800, "status": "Approved"},
    {"department": "HR", "amount": 3200, "status": "Approved"},
    {"department": "Finance", "amount": 5000, "status": "Approved"},
    {"department": "IT", "amount": 1500, "status": "Pending"},
    {"department": "Finance", "amount": 2500, "status": "Approved"},
    {"department": "HR", "amount": 2400, "status": "Rejected"},
    {"department": "IT", "amount": 3600, "status": "Approved"},
    {"department": "Finance", "amount": 4000, "status": "Approved"}
]

# Task:
# 1. Calculate the total approved transaction amount for each department.
# 2. Calculate the number of approved transactions.
# 3. Calculate the average approved transaction amount.
# 4. Find the highest approved transaction amount.
# 5. Display departments with a total approved amount above 6000.
# 6. Sort the displayed departments by highest transaction amount in descending order.
# 7. Print all calculated information.

# Expected output:
# Finance: Total = 11500, Count = 3, Average = 3833.33, Highest = 5000
# IT: Total = 10600, Count = 3, Average = 3533.33, Highest = 4200

result = {}
for x in transactions:
    dept = x["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0,
            "highest": 0
        }
    if x["status"] == "Approved":
        result[dept]["total"] += x["amount"]
        result[dept]["count"] += 1
        if x["amount"] > result[dept]["highest"]:
            result[dept]["highest"] = x["amount"]
selected = []
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["total"] > 6000:
        selected.append(x)
ordered = sorted(selected, key=lambda x: -result[x]["highest"])
for x in ordered:
    print(x, result[x]["total"], result[x]["count"], result[x]["average"], result[x]["highest"])