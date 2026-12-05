# Day 15 - List & Dictionary Comprehension

employees = [
    {"name": "Alice", "salary": 70000},
    {"name": "Bob", "salary": 85000},
    {"name": "Charlie", "salary": 60000}
]

salary_data = {}

for employee in employees:
    salary_data[employee["name"]] = employee["salary"]

print(salary_data)

# Dictionary comprehension:

salary_data = {
    employee["name"]: employee["salary"]
    for employee in employees
}

print(salary_data)

# Day 15 - Practice 1

employees = [
    {"name": "Alice", "department": "IT"},
    {"name": "Bob", "department": "Finance"},
    {"name": "Charlie", "department": "HR"},
    {"name": "David", "department": "IT"}
]

# Given the following data, use Dictionary Comprehension to create a dictionary where:
# - The key is the employee's name.
# - The value is the employee's department.

result = {employee["name"]: employee["department"] for employee in employees}
print(result)

# Day 15 - Practice 2

employees = [
    {"name": "Alice", "salary": 70000},
    {"name": "Bob", "salary": 85000},
    {"name": "Charlie", "salary": 60000},
    {"name": "David", "salary": 90000},
    {"name": "Emma", "salary": 75000}
]

# Given the following data, use Dictionary Comprehension to create a dictionary containing 
# only employees whose salary is greater than or equal to 75,000.
# The key should be the employee's name, and the value should be their salary.

result = {employee["name"]: employee["salary"] for employee in employees if employee["salary"] >= 75000}
print(result)

# Day 15 - Practice 3

employees = [
    {"name": "Alice", "department": "IT", "salary": 70000},
    {"name": "Bob", "department": "Finance", "salary": 85000},
    {"name": "Charlie", "department": "IT", "salary": 95000},
    {"name": "David", "department": "HR", "salary": 60000},
    {"name": "Emma", "department": "Finance", "salary": 90000}
]

# Complete the following tasks:
# 1. Create a dictionary using Dictionary Comprehension.
# 2. Use employee names as keys and salaries as values.
# 3. Sort employees by salary in descending order.
# 4. Print only the top 3 employees.

result = {employee["name"]: employee["salary"] for employee in employees}
top_3 = sorted(
    result.items(),
    key=lambda x: x[1],
    reverse=True
)[:3]
print(top_3)

# Day 15 - Practice 4

employees = [
    {"name": "Alice", "department": "IT", "salary": 70000},
    {"name": "Bob", "department": "Finance", "salary": 85000},
    {"name": "Charlie", "department": "IT", "salary": 95000},
    {"name": "David", "department": "HR", "salary": 60000},
    {"name": "Emma", "department": "Finance", "salary": 90000},
    {"name": "Frank", "department": "HR", "salary": 75000}
]

# Calculate the total salary for each department.
# Store the department names as dictionary keys and total salaries as values.
# Sort the departments by total salary in descending order.
# Print the top 2 departments.

departments = {}
for employee in employees:
    dept = employee["department"]
    if dept not in departments:
        departments[dept] = 0
    departments[dept] += employee["salary"]

result = sorted(
    departments.items(),
    key=lambda x: x[1],
    reverse=True
)[:2]
print(result)

# Day 15 - Practice 5

employees = [
    {"name": "Alice", "department": "IT", "salary": 70000},
    {"name": "Bob", "department": "Finance", "salary": 85000},
    {"name": "Charlie", "department": "IT", "salary": 95000},
    {"name": "David", "department": "HR", "salary": 60000},
    {"name": "Emma", "department": "Finance", "salary": 90000},
    {"name": "Frank", "department": "HR", "salary": 75000},
    {"name": "Grace", "department": "IT", "salary": 80000}
]

# 1. Calculate the average salary for each department.
# 2. Store the results in a dictionary using Dictionary Comprehension.
# 3. Include only departments with an average salary greater than or equal to 80,000.
# 4. Sort the departments by average salary in descending order.

averages = {}
for employee in employees:
    dept = employee["department"]
    if dept not in averages:
        averages[dept] = {
            "total": 0,
            "count": 0,
            "average":0
        }
    averages[dept]["total"] += employee["salary"]
    averages[dept]["count"] += 1
    averages[dept]["average"] = averages[dept]["total"] / averages[dept]["count"]

result = {
    dept: averages[dept]["average"]
    for dept in averages
    if averages[dept]["average"] >= 80000
}

result = dict(sorted(
    result.items(),
    key=lambda x: x[1],
    reverse=True
))

print(result)

# Day 15 - Test 1

employees = [
    {"name": "Alice", "department": "IT", "salary": 70000},
    {"name": "Bob", "department": "Finance", "salary": 85000},
    {"name": "Charlie", "department": "IT", "salary": 95000},
    {"name": "David", "department": "HR", "salary": 60000},
    {"name": "Emma", "department": "IT", "salary": 80000}
]

# Given the following data, create a dictionary containing only employees from the IT department.
# The employee's name should be the key, and their salary should be the value.

IT_employees = {employee["name"]: employee["salary"] for employee in employees
                if employee["department"] == "IT"}
print(IT_employees)

# Day 15 - Test 2

sales = [
    {"department": "IT", "amount": 12000},
    {"department": "HR", "amount": 8000},
    {"department": "IT", "amount": 15000},
    {"department": "Finance", "amount": 20000},
    {"department": "HR", "amount": 7000},
    {"department": "Finance", "amount": 10000}
]

# Calculate the total sales for each department using a dictionary.
# Expected output:
# {
#     "IT": 27000,
#     "HR": 15000,
#     "Finance": 30000
# }

total_sales = {}
for sale in sales:
    dept = sale["department"]
    if dept not in total_sales:
        total_sales[dept] = 0
    total_sales[dept] += sale["amount"]
print(total_sales)

# Day 15 - Test 3

employees = [
    {"name": "Alice", "department": "IT", "salary": 70000},
    {"name": "Bob", "department": "Finance", "salary": 85000},
    {"name": "Charlie", "department": "IT", "salary": 90000},
    {"name": "David", "department": "HR", "salary": 60000},
    {"name": "Emma", "department": "Finance", "salary": 95000}
]

# Calculate the total salary and employee count for each department.
# Store both values in a nested dictionary.
# Expected output:
# {
#    "IT": {"total": 160000, "count": 2},
#     "Finance": {"total": 180000, "count": 2},
#     "HR": {"total": 60000, "count": 1}
# }

departments = {}
for employee in employees:
    dept = employee["department"]
    if dept not in departments:
        departments[dept] = {
            "total": 0,
            "count": 0
        }
    departments[dept]["total"] += employee["salary"]
    departments[dept]["count"] += 1
print(departments)

# Day 15 - Test 4

averages = {
    "IT": 82000,
    "Finance": 95000,
    "HR": 65000,
    "Marketing": 88000
}

# Given the following dictionary, sort the departments by average salary in descending order
# and return only the top 2 departments.

top_2 = dict(sorted(
    averages.items(),
    key=lambda x: x[1],
    reverse=True
)[:2])
print(top_2)

# Day 15 - Test 5

employees = [
    {"name": "Alice", "department": "IT", "salary": 70000},
    {"name": "Bob", "department": "Finance", "salary": 90000},
    {"name": "Charlie", "department": "IT", "salary": 95000},
    {"name": "David", "department": "HR", "salary": 60000},
    {"name": "Emma", "department": "Finance", "salary": 80000},
    {"name": "Frank", "department": "HR", "salary": 75000},
    {"name": "Grace", "department": "IT", "salary": 85000}
]

# 1. Calculate the average salary for each department.
# 2. Store the results in a dictionary using Dictionary Comprehension.
# 3. Include only departments with an average salary greater than or equal to 80,000.
# 4. Sort the results by average salary in descending order.

# Expected output:
# {
#     "IT": 83333.33,
#     "Finance": 85000.0
# }

averages = {}
for employee in employees:
    dept = employee["department"]
    if dept not in averages:
        averages[dept] = {
            "total": 0,
            "count": 0,
            "average": 0
        }
    averages[dept]["total"] += employee["salary"]
    averages[dept]["count"] += 1
    averages[dept]["average"] = averages[dept]["total"] / averages[dept]["count"]

result = {dept: averages[dept]["average"] for dept in averages if averages[dept]["average"] >= 80000}

result = dict(sorted(
    result.items(),
    key=lambda x: x[1],
    reverse=True
))

print(result)