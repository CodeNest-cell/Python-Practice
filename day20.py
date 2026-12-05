# Day 20 - CSV Data Cleaning

# Day 20 - Practice 1

employees = [
    {"name": "Alice", "salary": "5000"},
    {"name": "Bob", "salary": ""},
    {"name": "Charlie", "salary": "7000"},
    {"name": "David", "salary": ""},
    {"name": "Emma", "salary": "6000"}
]

# 1. Calculates the total salary.
# 2. Skips employees with missing salaries.
# 3. Prints the total salary.

total_salary = 0
for employee in employees:
    if employee["salary"] == "":
        continue
    total_salary += int(employee["salary"])
print(total_salary)

# Day 20 - Practice 2

employees = [
    {"name": "Alice", "salary": "5000"},
    {"name": "Bob", "salary": ""},
    {"name": "Charlie", "salary": "7000"},
    {"name": "David", "salary": "invalid"},
    {"name": "Emma", "salary": "6000"}
]

# 1. Skips empty salaries.
# 2. Skips salaries that cannot be converted into integers.
# 3. Calculates the total salary.
# 4. Prints the total.

total_salary = 0
for employee in employees:
    if employee["salary"] == "":
        continue
    try:
        total_salary += int(employee["salary"])
    except ValueError:
        continue
print(total_salary)

# Day 20 - Practice 3

employees = [
    {"name": "Alice", "department": "IT", "salary": "5000"},
    {"name": "Bob", "department": "", "salary": "4000"},
    {"name": "Charlie", "department": "IT", "salary": "7000"},
    {"name": "David", "department": "HR", "salary": "invalid"},
    {"name": "Emma", "department": "HR", "salary": "6000"}
]

# 1. Skips employees with missing departments.
# 2. Skips invalid salaries.
# 3. Calculates the total salary for each department.
# 4. Prints the department totals.

result = {}
for employee in employees:
    dept = employee["department"]
    if dept == "":
        continue
    if dept not in result:
        result[dept] = 0
    try:
        result[dept] += int(employee["salary"])
    except ValueError:
        continue
print(result)

# Day 20 - Practice 4

sales = [
    {"department": "IT", "amount": "5000"},
    {"department": "HR", "amount": "3000"},
    {"department": "IT", "amount": "invalid"},
    {"department": "", "amount": "2000"},
    {"department": "Finance", "amount": "4000"},
    {"department": "HR", "amount": "5000"},
    {"department": "IT", "amount": "6000"}
]

# 1. Skips records with missing departments.
# 2. Skips invalid amounts using try-except.
# 3. Calculates the total sales for each department.
# 4. Counts the number of valid sales records for each department.
# 5. Prints the results.

result = {}
for sale in sales:
    dept = sale["department"]
    if dept == "":
        continue
    if dept not in result:
        result[dept] = {
            "total_sales": 0,
            "count": 0
        }
    try:
        result[dept]["total_sales"] += int(sale["amount"])
        result[dept]["count"] += 1
    except ValueError:
        continue
print(result)