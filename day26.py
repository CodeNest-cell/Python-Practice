# Day 26 - Advanced Data Analysis

# Day 26 - Practice 1

sales = [
    {"department": "IT", "amount": 1200, "status": "approved"},
    {"department": "HR", "amount": 800, "status": "approved"},
    {"department": "IT", "amount": 900, "status": "pending"},
    {"department": "Finance", "amount": 1500, "status": "approved"},
    {"department": "HR", "amount": 1100, "status": "pending"},
    {"department": "IT", "amount": 1800, "status": "approved"},
    {"department": "Finance", "amount": 700, "status": "pending"},
    {"department": "Finance", "amount": 2000, "status": "approved"}
]

# 1. Group the data by department.
# 2. Calculate the total amount of approved sales for each department.
# 3. Count the number of approved sales for each department.
# 4. Calculate the average approved sales amount for each department.
#
# Expected output:
# {
#  'HR': {'total': 800, 'count': 1, 'average': 800.0},
#  'Finance': {'total': 3500, 'count': 2, 'average': 1750.0},
#  'IT': {'total': 3000, 'count': 2, 'average': 1500.0}
# }

departments = set(x["department"] for x in sales)
result = {}
for dept in departments:
    result[dept] = {
        "total": 0,
        "count": 0
    }
    for x in sales:
        if x["status"] == "approved" and x["department"] == dept:
            result[dept]["total"] += x["amount"]
            result[dept]["count"] += 1
    result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
print(result)

# Day 26 - Practice 2

sales = [
    {"department": "IT", "amount": 1200},
    {"department": "HR", "amount": 800},
    {"department": "IT", "amount": 900},
    {"department": "Finance", "amount": 1500},
    {"department": "HR", "amount": 1100},
    {"department": "IT", "amount": 1800},
    {"department": "Finance", "amount": 700},
    {"department": "Finance", "amount": 2000},
    {"department": "HR", "amount": 1600}
]

# Task:
# 1. Calculate the total sales amount for each department.
# 2. Calculate the average sales amount for each department.
# 3. Sort departments by total sales in descending order.
# 4. Store the top 2 departments in a new variable.

# Expected output:
# [
#     {'department': 'Finance', 'total': 4200, 'average': 1400},
#     {'department': 'IT', 'total': 3900, 'average': 1300}
# ]

departments = set(x["department"] for x in sales)
result = {}
for dept in departments:
    result[dept] = {
        "total": 0,
        "count": 0
    }
    for x in sales:
        if x["department"] == dept:
            result[dept]["total"] += x["amount"]
            result[dept]["count"] += 1
    result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
top_2 = sorted(
    result,
    key=lambda x: result[x]["total"],
    reverse=True
)[:2]
answer = []
for dept in top_2:
    answer.append({
        "department": dept,
        "total": result[dept]["total"],
        "average": result[dept]["average"]
    })
print(answer)

# Day 26 - Practice 3

transactions = [
    {"department": "IT", "amount": 1200, "status": "approved", "days_overdue": 0},
    {"department": "HR", "amount": 800, "status": "approved", "days_overdue": 5},
    {"department": "IT", "amount": 900, "status": "pending", "days_overdue": 0},
    {"department": "Finance", "amount": 1500, "status": "approved", "days_overdue": 12},
    {"department": "HR", "amount": 1100, "status": "approved", "days_overdue": 15},
    {"department": "IT", "amount": 1800, "status": "approved", "days_overdue": 8},
    {"department": "Finance", "amount": 700, "status": "pending", "days_overdue": 20},
    {"department": "Finance", "amount": 2000, "status": "approved", "days_overdue": 3},
    {"department": "HR", "amount": 1600, "status": "approved", "days_overdue": 0}
]

# Task:
# 1. Group transactions by department.
# 2. Calculate the total amount of approved transactions.
# 3. Count approved transactions with days_overdue greater than 7.
# 4. Calculate the total amount of those overdue transactions.
# 5. Calculate the overdue rate:
#    overdue count / total approved count * 100
# 6. Sort departments by overdue rate in descending order.

# Expected output:
# A dictionary containing each department's:
# total_approved, overdue_count, overdue_total, overdue_rate
# Sorted by overdue_rate from highest to lowest.

departments = set(x["department"] for x in transactions)
result = {}
for dept in departments:
    result[dept] = {
        "total_approved": 0,
        "count_total": 0,
        "overdue_count": 0,
        "overdue_total": 0
    }
    for x in transactions:
        if x["status"] == "approved" and x["department"] == dept:
            result[dept]["total_approved"] += x["amount"]
            result[dept]["count_total"] += 1
            if x["days_overdue"] > 7:
                result[dept]["overdue_count"] += 1
                result[dept]["overdue_total"] += x["amount"]
    result[dept]["overdue_rate"] = result[dept]["overdue_count"] / result[dept]["count_total"] * 100
ordered = sorted(
    result,
    key=lambda x: result[x]["overdue_rate"],
    reverse=True
)
answer = {}
for dept in ordered:
    answer[dept] = {
        "total_approved": result[dept]["total_approved"],
        "overdue_count": result[dept]["overdue_count"],
        "overdue_total": result[dept]["overdue_total"],
        "overdue_rate": result[dept]["overdue_rate"]
    }
print(answer)

# Day 26 - Test Q1

employees = [
    {"name": "John", "department": "IT", "salary": 75000, "performance": 85},
    {"name": "Sarah", "department": "Finance", "salary": 82000, "performance": 92},
    {"name": "Mike", "department": "IT", "salary": 65000, "performance": 78},
    {"name": "Emma", "department": "HR", "salary": 90000, "performance": 95},
    {"name": "David", "department": "Finance", "salary": 70000, "performance": 88},
    {"name": "Lisa", "department": "IT", "salary": 95000, "performance": 91},
    {"name": "James", "department": "HR", "salary": 60000, "performance": 82}
]

# Task:
# 1. Group employees by department.
# 2. Calculate the total salary of employees with performance >= 85.
# 3. Count those employees.
# 4. Calculate their average salary.
# 5. Sort departments by total salary in descending order.

# Expected output:
# A dictionary containing each department's:
# total_salary, count, average_salary
# Sorted by total_salary from highest to lowest.

departments = set(x["department"] for x in employees)
result = {}
for dept in departments:
    result[dept] = {
        "total_salary": 0,
        "count": 0,
    }
    for x in employees:
        if x["department"] == dept and x["performance"] >= 85:
            result[dept]["total_salary"] += x["salary"]
            result[dept]["count"] += 1
    result[dept]["average_salary"] = result[dept]["total_salary"] / result[dept]["count"]
departments = sorted(
    result,
    key=lambda x: result[x]["total_salary"],
    reverse=True
)
answer = {}
for dept in departments:
    answer[dept] = {
        "total_salary": result[dept]["total_salary"],
        "count": result[dept]["count"],
        "average_salary": result[dept]["average_salary"]
    }
print(answer)

# Day 26 - Test Q2

transactions = [
    {"department": "IT", "amount": 1200, "status": "approved", "days_overdue": 3},
    {"department": "HR", "amount": 800, "status": "approved", "days_overdue": 12},
    {"department": "IT", "amount": 900, "status": "pending", "days_overdue": 15},
    {"department": "Finance", "amount": 1500, "status": "approved", "days_overdue": 20},
    {"department": "HR", "amount": 1100, "status": "approved", "days_overdue": 5},
    {"department": "IT", "amount": 1800, "status": "approved", "days_overdue": 10},
    {"department": "Finance", "amount": 700, "status": "pending", "days_overdue": 25},
    {"department": "Finance", "amount": 2000, "status": "approved", "days_overdue": 2},
    {"department": "HR", "amount": 1600, "status": "approved", "days_overdue": 18}
]

# Task:
# 1. Group transactions by department.
# 2. Calculate the total amount of approved transactions.
# 3. Count approved transactions.
# 4. Calculate the total amount of approved transactions
#    with days_overdue >= 10.
# 5. Calculate the percentage of approved transactions
#    that are overdue (days_overdue >= 10).
#    overdue count / total approved count * 100
# 6. Sort departments by overdue percentage in descending order.

# Expected output:
# A dictionary containing:
# total_approved, approved_count, overdue_total, overdue_rate
# Sorted by overdue_rate from highest to lowest.

departments = set(x["department"] for x in transactions)
departments = {}
for dept in departments:
    departments[dept] = {
        "total_approved": 0,
        "approved_count": 0,
        "overdue_total": 0,
        "overdue_count": 0
    }
    for x in transactions:
        if x["department"] == dept and x["status"] == "approved":
            departments[dept]["total_approved"] += x["amount"]
            departments[dept]["approved_count"] += 1
            if x["days_overdue"] >= 10:
                departments[dept]["overdue_total"] += x["amount"]
                departments[dept]["overdue_count"] += 1
    departments[dept]["overdue_rate"] = departments[dept]["overdue_count"] / departments[dept]["approved_count"] * 100
ordered = sorted(
    departments,
    key=lambda x: departments[x]["overdue_rate"],
    reverse=True
)
answer = {}
for dept in ordered:
    answer[dept] = {
        "total_approved": departments[dept]["total_approved"],
        "approved_count": departments[dept]["approved_count"],
        "overdue_total": departments[dept]["overdue_total"],
        "overdue_rate": departments[dept]["overdue_rate"]
    }
print(answer)

# Day 26 - Test Q3

sales = [
    {"department": "IT", "amount": 1200, "status": "approved"},
    {"department": "HR", "amount": 800, "status": "approved"},
    {"department": "IT", "amount": 900, "status": "pending"},
    {"department": "Finance", "amount": 1500, "status": "approved"},
    {"department": "HR", "amount": 1100, "status": "approved"},
    {"department": "IT", "amount": 1800, "status": "approved"},
    {"department": "Finance", "amount": 700, "status": "pending"},
    {"department": "Finance", "amount": 2000, "status": "approved"},
    {"department": "HR", "amount": 1600, "status": "approved"}
]

# Task:
# 1. Calculate the total approved sales for each department.
# 2. Calculate the average approved sales for each department.
# 3. Include only departments with an average >= 1200.
# 4. Sort the remaining departments by average sales
#    in descending order.
# 5. Store the top 2 departments in a new variable.

# Expected output:
# A list of dictionaries containing:
# department, total, average

departments = set(x["department"] for x in sales)
result = {}
for dept in departments:
    result[dept] = {
        "total": 0,
        "count": 0
    }
    for x in sales:
        if x["department"] == dept and x["status"] == "approved":
            result[dept]["total"] += x["amount"]
            result[dept]["count"] += 1
    result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
selected = {}
for dept in result:
    if result[dept]["average"] >= 1200:
        selected[dept] = dept
top_2 = sorted(
    selected,
    key=lambda x: result[x]["average"],
    reverse=True
)[:2]
answer = []
for dept in top_2:
    answer.append({
    "department": dept,
    "total": result[dept]["total"],
    "average": result[dept]["average"]
})
print(answer)

# Day 26 - Test Q4

employees = [
    {"name": "John", "department": "IT", "salary": 75000, "performance": 85},
    {"name": "Sarah", "department": "Finance", "salary": 82000, "performance": 92},
    {"name": "Mike", "department": "IT", "salary": 65000, "performance": 78},
    {"name": "Emma", "department": "HR", "salary": 90000, "performance": 95},
    {"name": "David", "department": "Finance", "salary": 70000, "performance": 88},
    {"name": "Lisa", "department": "IT", "salary": 95000, "performance": 91},
    {"name": "James", "department": "HR", "salary": 60000, "performance": 82},
    {"name": "Anna", "department": "Finance", "salary": 88000, "performance": 75}
]

# Task:
# 1. Group employees by department.
# 2. Calculate the total salary of employees with performance >= 85.
# 3. Count those employees.
# 4. Calculate their average salary.
# 5. Include only departments with at least 2 qualifying employees.
# 6. Sort departments by total salary in descending order.

# Expected output:
# A dictionary containing:
# total_salary, count, average_salary

departments = set(x["department"] for x in employees)
result = {}
for dept in departments:
    if sum(x["department"] == dept and x["performance"] >= 85 for x in employees) >= 2:
        result[dept] = {
            "total_salary": 0,
            "count": 0
        }
        for x in employees:
            if x["department"] == dept and x["performance"] >= 85:
                result[dept]["total_salary"] += x["salary"]
                result[dept]["count"] += 1
        result[dept]["average_salary"] = result[dept]["total_salary"] / result[dept]["count"]
ordered = sorted(
    result,
    key=lambda x: result[x]["total_salary"],
    reverse=True
)
answer = {}
for dept in ordered:
    answer[dept] = {
        "total_salary": result[dept]["total_salary"],
        "count": result[dept]["count"],
        "average_salary": result[dept]["average_salary"]
    }
print(answer)

# Day 26 - Test Q5

transactions = [
    {"department": "IT", "amount": 1200, "status": "approved", "days_overdue": 5},
    {"department": "HR", "amount": 800, "status": "approved", "days_overdue": 12},
    {"department": "IT", "amount": 900, "status": "pending", "days_overdue": 15},
    {"department": "Finance", "amount": 1500, "status": "approved", "days_overdue": 20},
    {"department": "HR", "amount": 1100, "status": "approved", "days_overdue": 15},
    {"department": "IT", "amount": 1800, "status": "approved", "days_overdue": 10},
    {"department": "Finance", "amount": 700, "status": "pending", "days_overdue": 25},
    {"department": "Finance", "amount": 2000, "status": "approved", "days_overdue": 3},
    {"department": "HR", "amount": 1600, "status": "approved", "days_overdue": 0},
    {"department": "IT", "amount": 2200, "status": "approved", "days_overdue": 20}
]

# Task:
# 1. Group transactions by department.
# 2. Calculate the total amount of approved transactions.
# 3. Count approved transactions.
# 4. Calculate the total amount of approved transactions
#    with days_overdue >= 10.
# 5. Calculate the overdue rate:
#    overdue count / approved count * 100.
# 6. Include only departments with total_approved >= 3000.
# 7. Sort the remaining departments by overdue_rate
#    in descending order.
# 8. Store the top 2 departments.

# Expected output:
# A list of dictionaries containing:
# department, total_approved, approved_count,
# overdue_total, overdue_rate

departments = set(x["department"] for x in transactions)
result = {}
for dept in departments:
    result[dept] = {
        "total_approved": 0,
        "approved_count": 0,
        "overdue_total": 0,
        "overdue_count": 0
    }
    for x in transactions:
        if x["department"] == dept and x["status"] == "approved":
            result[dept]["total_approved"] += x["amount"]
            result[dept]["approved_count"] += 1
            if x["days_overdue"] >= 10:
                result[dept]["overdue_total"] += x["amount"]
                result[dept]["overdue_count"] += 1
    result[dept]["overdue_rate"] = result[dept]["overdue_count"] / result[dept]["approved_count"] * 100
selected = []
for dept in result:
    if result[dept]["total_approved"] >= 3000:
        selected.append(dept)
top_2 = sorted(
    selected,
    key=lambda x: result[x]["overdue_rate"],
    reverse=True
)[:2]
answer = []
for dept in top_2:
    answer.append({
        "department": dept,
        "total_approved": result[dept]["total_approved"],
        "approved_count": result[dept]["approved_count"],
        "overdue_total": result[dept]["overdue_total"],
        "overdue_rate": result[dept]["overdue_rate"]
    })
print(answer)