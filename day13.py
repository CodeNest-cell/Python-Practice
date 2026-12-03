# Day 12 - Functions + Filtering + Sorting

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000},
    {"name": "David", "department": "IT", "salary": 70000}
]

# Create a function that returns employees whose salary is at least 80000.

def filter_employees(employees):
    result = []

    for employee in employees:
        if employee["salary"] >= 80000:
            result.append(employee)

    return result

high_salary = filter_employees(employees)
print(high_salary)

# Day 13 - Practice 1

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000},
    {"name": "David", "department": "IT", "salary": 70000}
]

# Create a function called filter_department() that:
# 1. Takes employees and department as parameters.
# 2. Finds employees belonging to the specified department.
# 3. Returns a list of matching employees.

# Expected output:
# ['John', 'Mike', 'David']

def filter_department(employees, department):
    result = []
    for employee in employees:
        if employee["department"] == department:
            result.append(employee["name"])
    return result

print(filter_department(employees, "IT"))

# Day 13 - Practice 2

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000},
    {"name": "David", "department": "IT", "salary": 70000}
]

# Create a function called average_salary(employees, department) that:
# 1. Calculates the total salary of employees in the specified department.
# 2. Counts the number of employees in that department.
# 3. Returns the average salary.

def average_salary(employees, department):
    total_salary = 0
    count = 0
    for employee in employees:
        if employee["department"] == department:
            total_salary += employee["salary"]
            count += 1
    return total_salary / count 

print(average_salary(employees, "IT"))

# Day 13 - Practice 3

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000},
    {"name": "David", "department": "IT", "salary": 70000}
]

# Create a function called department_analysis(employees) that:
# 1. Calculates the total salary for each department.
# 2. Calculates the number of employees in each department.
# 3. Returns a dictionary containing each department's average salary.

# Expected result:
# {
#     "IT": 81666.67,
#     "HR": 65000,
#     "Finance": 75000
# }

def department_analysis(employees):
    department = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in department:
            department[dept] = {
                "total_salary": 0,
                "count": 0
            }
        department[dept]["total_salary"] += employee["salary"]
        department[dept]["count"] += 1
        department[dept]["average"] = department[dept]["total_salary"] / department[dept]["count"]
    result = {}
    for dept in department:
        result[dept] = department[dept]["average"]
    return result

print(department_analysis(employees))

# Day 13 - Practice 4

# Using the department_analysis() function:
# 1. Sort departments by average salary in descending order.
# 2. Return the top 2 departments.
# 3. Display each department's name and average salary.

# Expected output:
# [
#     ("IT", 81666.67),
#     ("Finance", 75000.0)
# ]

averages = department_analysis(employees)

top_2 = sorted(
    averages,
    key=lambda dept: averages[dept],
    reverse=True
)[:2]

result = []
for dept in top_2:
    result.append((dept, averages[dept]))

print(result)

# Day 13 - Test 1

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000}
]

# Create a function called filter_high_salary(employees) that:
# 1. Finds employees with a salary greater than or equal to 80000.
# 2. Stores their names in a list.
# 3. Returns the list.

def filter_high_salary(employees):
    result = []
    for employee in employees:
        if employee["salary"] >= 80000:
            result.append(employee["name"])
    return result

result = filter_high_salary(employees)
print(result)

# Day 13 - Test 2

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000}
]

# Create a function called department_totals(employees) that:
# 1. Calculates the total salary for each department.
# 2. Stores the results in a dictionary.
# 3. Returns the dictionary.

# Expected output:
# {
#     "IT": 175000,
#     "HR": 65000,
#     "Finance": 75000
# }

def department_totals(employees):
    results = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in results:
            results[dept] = 0
        results[dept] += employee["salary"]
    return results

results = department_totals(employees)
print(results)

# Day 13 - Test 3

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000}
]

# Create a function called department_average(employees, department) that:
# 1. Calculates the total salary for the specified department.
# 2. Counts the number of employees in that department.
# 3. Returns the average salary.

# Expected output:
# department_average(employees, "IT")
# 87500.0

def department_average(employees, department):
    total_salary = 0
    count = 0
    for employee in employees:
        if employee["department"] == department:
            total_salary += employee["salary"]
            count += 1
    return total_salary/count

print(department_average(employees, "IT"))

# Day 13 - Test 4

averages = {
    "IT": 87500,
    "HR": 65000,
    "Finance": 75000
}

# 1. Sorts departments by average salary in descending order.
# 2. Selects the top 2 departments.
# 3. Returns a list of department names.

# Expected output:
# ["IT", "Finance"]

top_2 = sorted(
    averages,
    key=averages.get,
    reverse=True
)[:2]

print(top_2)

# Day 13 - Test 5

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 65000},
    {"name": "Mike", "department": "IT", "salary": 95000},
    {"name": "Anna", "department": "Finance", "salary": 75000}
]

# Create a function called top_departments(employees) that:
# 1. Calculates the average salary for each department.
# 2. Sorts departments by average salary in descending order.
# 3. Returns the top 2 departments with their average salaries as tuples.

# Expected output:
# [
#     ("IT", 87500.0),
#     ("Finance", 75000.0)
# ]

def top_departments(employees):
    department_data = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in department_data:
            department_data[dept] = {
                "total": 0,
                "count": 0
            }
        department_data[dept]["total"] += employee["salary"]
        department_data[dept]["count"] += 1
        department_data[dept]["average"] = department_data[dept]["total"] / department_data[dept]["count"]
    top_2 = sorted(
        department_data,
        key=lambda dept: department_data[dept]["average"],
        reverse=True
    )[:2]
    result = []
    for dept in top_2:
        result.append((dept, department_data[dept]["average"]))
    return result

result = top_departments(employees)
print(result)



