# Day 32 - CSV Data Cleaning & Validation

# Day 32 - Practice 1

# employees5.csv
# name,department
# Alice, IT
# Bob, HR
# Charlie, Finance
# David, IT
# Emma, HR

# Read the data using csv.DictReader.
# Remove unnecessary spaces from the name and department values.
# Store the cleaned data in a list named cleaned_employees.
# Each employee should be stored as a dictionary.

# Expected output:
# [
#     {"name": "Alice", "department": "IT"},
#     {"name": "Bob", "department": "HR"},
#     {"name": "Charlie", "department": "Finance"},
#     {"name": "David", "department": "IT"},
#     {"name": "Emma", "department": "HR"}
# ]

import csv
with open("employees5.csv", "r") as file:
    reader = csv.DictReader(file)
    cleaned_employees = []
    for row in reader:
        name = row["name"].strip()
        dept = row["department"].strip()
        cleaned_employees.append({
            "name": name, 
            "department": dept})
    print(cleaned_employees)

# Day 32 - Practice 2

# employees6.csv
# name,department,salary
# Alice,IT,80000
# Bob,,60000
# Charlie,Finance,
# David,HR,70000
# Emma,,90000

# Read the data using csv.DictReader.
# Replace missing departments with "Unknown".
# Replace missing salaries with 0.
# Convert all salaries into integers.
# Store the cleaned data in a list named cleaned_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Bob", "department": "Unknown", "salary": 60000},
#     {"name": "Charlie", "department": "Finance", "salary": 0},
#     {"name": "David", "department": "HR", "salary": 70000},
#     {"name": "Emma", "department": "Unknown", "salary": 90000}
# ]

import csv
with open("employees6.csv", "r") as file:
    reader = csv.DictReader(file)
    cleaned_employees = []
    for row in reader:
        name = row["name"].strip()
        if row["department"].strip() == "":
            department = "Unknown"
        else:
            department = row["department"].strip()
        if row["salary"].strip() == "":
            salary = 0
        else:
            salary = int(row["salary"].strip())
        cleaned_employees.append({
            "name": name,
            "department": department,
            "salary": salary
        })
    print(cleaned_employees)

# Day 32 - Practice 3

# employees7.csv
# name,department,salary
# Alice,IT,80000
# Bob,HR,unknown
# Charlie,Finance,75000
# David,IT,invalid
# Emma,HR,90000

# Read the data using csv.DictReader.
# Convert salary into an integer.
# If salary cannot be converted into an integer, replace it with 0.
# Store the cleaned data in a list named cleaned_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Bob", "department": "HR", "salary": 0},
#     {"name": "Charlie", "department": "Finance", "salary": 75000},
#     {"name": "David", "department": "IT", "salary": 0},
#     {"name": "Emma", "department": "HR", "salary": 90000}
# ]

import csv
with open("employees7.csv", "r") as file:
    reader = csv.DictReader(file)
    cleaned_employees = []
    for row in reader:
        try:
            salary = int(row["salary"])
        except ValueError:
            salary = 0
        cleaned_employees.append({
            "name": row["name"],
            "department": row["department"],
            "salary": salary
        })
    print(cleaned_employees)

# Day 32 - Practice 4

# employees8.csv
# name,department,salary
# Alice,IT,80000
# Bob,HR,0
# Charlie,Finance,75000
# David,IT,invalid
# Emma,HR,90000

# Read the data using csv.DictReader.
# Convert salary into an integer.
# If salary cannot be converted, use 0.
# Keep only employees whose salary is greater than 0.
# Store the valid employees in a list named valid_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Charlie", "department": "Finance", "salary": 75000},
#     {"name": "Emma", "department": "HR", "salary": 90000}
# ]

import csv
with open("employees8.csv", "r") as file:
    reader = csv.DictReader(file)
    valid_employees = []
    for row in reader:
        try:
            salary = int(row["salary"])
        except ValueError:
            salary = 0
        if salary > 0:
            valid_employees.append({
                "name": row["name"],
                "department": row["department"],
                "salary": salary
            })
    print(valid_employees)

# Day 32 - Practice 5

# employees9.csv
# name,department,salary
# Alice,IT,80000
# Bob,HR,invalid
# Charlie,Finance,75000
# David,IT,0
# Emma,HR,90000
# Frank,Finance,unknown

# Read the data using csv.DictReader.
# Convert salary into an integer.
# Skip rows where salary cannot be converted.
# Skip employees whose salary is less than or equal to 0.
# Store only valid employees in a list named valid_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Charlie", "department": "Finance", "salary": 75000},
#     {"name": "Emma", "department": "HR", "salary": 90000}
# ]

import csv
with open("employees9.csv", "r") as file:
    reader = csv.DictReader(file)
    valid_employees = []
    for row in reader:
        try:
            salary = int(row["salary"])
        except ValueError:
            continue
        if salary <= 0:
            continue
        valid_employees.append({
            "name": row["name"],
            "department": row["department"],
            "salary": salary
        })
    print(valid_employees)

# Day 32 - Test 1

# employees10.csv
# name,department,salary
# Alice, IT ,80000
# Bob, HR ,60000
# Charlie, Finance ,75000
# David, IT ,90000

# Read the data using csv.DictReader.
# Remove unnecessary spaces from name and department.
# Convert salary into an integer.
# Store the cleaned data in a list named cleaned_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Bob", "department": "HR", "salary": 60000},
#     {"name": "Charlie", "department": "Finance", "salary": 75000},
#     {"name": "David", "department": "IT", "salary": 90000}
# ]

import csv
with open("employees10.csv", "r") as file:
    reader = csv.DictReader(file)
    cleaned_employees = []
    for row in reader:
        name = row["name"].strip()
        department = row["department"].strip()
        salary = int(row["salary"])
        cleaned_employees.append({
            "name": name,
            "department": department,
            "salary": salary
        })
    print(cleaned_employees)

# Day 32 - Test 2

# employees11.csv
# name,department,salary
# Alice,IT,80000
# Bob,,60000
# Charlie,Finance,
# David,HR,70000
# Emma,,90000

# Read the data using csv.DictReader.
# Replace missing departments with "Unknown".
# Replace missing salaries with 0.
# Convert salaries into integers.
# Store the cleaned data in a list named cleaned_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Bob", "department": "Unknown", "salary": 60000},
#     {"name": "Charlie", "department": "Finance", "salary": 0},
#     {"name": "David", "department": "HR", "salary": 70000},
#     {"name": "Emma", "department": "Unknown", "salary": 90000}
# ]

import csv
with open("employees11.csv", "r") as file:
    reader = csv.DictReader(file)
    cleaned_employees = []
    for row in reader:
        if row["department"] == "":
            department = "Unknown"
        else:
            department = row["department"]
        if row["salary"] == "":
            salary = 0
        else:
            salary = int(row["salary"])
        cleaned_employees.append({
            "name": row["name"],
            "department": department,
            "salary": salary
        })
    print(cleaned_employees)

# Day 32 - Test 3

# employees12.csv
# name,department,salary
# Alice,IT,80000
# Bob,HR,unknown
# Charlie,Finance,75000
# David,IT,invalid
# Emma,HR,90000

# Read the data using csv.DictReader.
# Convert salary into an integer.
# If salary cannot be converted, replace it with 0.
# Store the cleaned data in a list named cleaned_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Bob", "department": "HR", "salary": 0},
#     {"name": "Charlie", "department": "Finance", "salary": 75000},
#     {"name": "David", "department": "IT", "salary": 0},
#     {"name": "Emma", "department": "HR", "salary": 90000}
# ]

import csv
with open("employees12.csv", "r") as file:
    reader = csv.DictReader(file)
    cleaned_employees = []
    for row in reader:
        try:
            salary = int(row["salary"])
        except ValueError:
            salary = 0
        cleaned_employees.append({
            "name": row["name"],
            "department": row["department"],
            "salary": salary
        })
    print(cleaned_employees)

# Day 32 - Test 4

# employees13.csv
# name,department,salary
# Alice,IT,80000
# Bob,HR,0
# Charlie,Finance,75000
# David,IT,invalid
# Emma,HR,90000

# Read the data using csv.DictReader.
# Convert salary into an integer.
# If salary cannot be converted, use 0.
# Keep only employees whose salary is greater than 0.
# Store valid employees in a list named valid_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Charlie", "department": "Finance", "salary": 75000},
#     {"name": "Emma", "department": "HR", "salary": 90000}
# ]

import csv
with open("employees13.csv", "r") as file:
    reader = csv.DictReader(file)
    valid_employees = []
    for row in reader:
        try:
            salary = int(row["salary"])
        except ValueError:
            salary = 0
        if salary > 0:
            valid_employees.append({
                "name": row["name"],
                "department": row["department"],
                "salary": salary
            })
    print(valid_employees)

# Day 32 - Test 5

# employees14.csv
# name,department,salary
# Alice, IT ,80000
# Bob, HR ,invalid
# Charlie, Finance ,75000
# David, IT ,0
# Emma, HR ,90000
# Frank, Finance ,unknown

# Read the data using csv.DictReader.
# Remove unnecessary spaces from name and department.
# Convert salary into an integer.
# Skip rows where salary cannot be converted.
# Skip employees whose salary is less than or equal to 0.
# Store valid employees in a list named valid_employees.

# Expected output:
# [
#     {"name": "Alice", "department": "IT", "salary": 80000},
#     {"name": "Charlie", "department": "Finance", "salary": 75000},
#     {"name": "Emma", "department": "HR", "salary": 90000}
# ]

import csv
with open("employees14.csv", "r") as file:
    reader = csv.DictReader(file)
    valid_employees = []
    for row in reader:
        name = row["name"].strip()
        department = row["department"].strip()
        try:
            salary = int(row["salary"])
        except ValueError:
            continue
        if salary <= 0:
            continue
        valid_employees.append({
            "name": name,
            "department": department,
            "salary": salary
        })
    print(valid_employees)