# Day 17 - Working with CSV Files

# Day 17 - Practice 1

# The following CSV file contains employee information.
# name,department,salary
# Alice,IT,70000
# Bob,HR,55000
# Charlie,IT,80000
# David,HR,60000

# Write Python code to:
# 1. Open employees.csv.
# 2. Read the file using csv.DictReader.
# 3. Print each employee's name and salary.
# 4. Convert salary into an integer before printing.

import csv

with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        salary = int(row["salary"])
        print(row["name"], salary)
    
# Day 17 - Practice 2

# Using the same employees.csv file, write Python code to:
# 1. Read the CSV file.
# 2. Calculate the total salary of all employees.
# 3. Calculate the average salary.
# 4. Print both results.

# Expected output:
# Total salary: 265000
# Average salary: 66250.0

import csv
with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    total_salary = 0
    count = 0
    for row in reader:
        salary = int(row["salary"])
        total_salary += salary
        count += 1
    average_salary = total_salary / count
    print("Total salary:", total_salary)
    print("Average salary:", average_salary)

# Day 17 - Practice 3

# Using employees.csv, write Python code to:
# 1. Calculate the total salary for each department.
# 2. Count the number of employees in each department.
# 3. Calculate the average salary for each department.
# 4. Print the results.

# Expected output:
# IT {'total': 150000, 'count': 2, 'average': 75000.0}
# HR {'total': 115000, 'count': 2, 'average': 57500.0}

import csv
with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])
        if dept not in result:
            result[dept] = {
                "total": 0,
                "count": 0
            }
        result[dept]["total"] += salary
        result[dept]["count"] += 1
    for dept in result:
        result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
        print(dept, result[dept])

# Day 17 - Test 1

# You have a CSV file called transactions.csv.
# department,amount
# IT,1200
# HR,800
# IT,500
# HR,700

# 1. Open the CSV file.
# 2. Read it using csv.DictReader.
# 3. Calculate the total transaction amount.

# Expected output:
# Total: 3200

import csv
with open("transactions.csv", "r") as file:
    reader = csv.DictReader(file)
    total = 0
    for row in reader:
        amount = int(row["amount"])
        total += amount
    print("Total:", total)

# Day 17 - Test 2

# Using transactions.csv, calculate the total transaction amount for each department.
# 1. Use csv.DictReader.
# 2. Use a dictionary to store department totals.
# 3. Convert amount into an integer.
# 4. Print each department's total.

# Expected output:
# IT 1700
# HR 1500

import csv
with open("transactions.csv", "r") as file:
    reader = csv.DictReader(file)
    departments = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        if dept not in departments:
            departments[dept] = 0
        departments[dept] += amount
    for dept in departments:
        print(dept, departments[dept])

# Day 17 - Test 3

# Using transactions.csv, calculate the following for each department:
# 1. Total transaction amount.
# 2. Number of transactions.
# 3. Average transaction amount.
# Use a nested dictionary.

# Expected output:
# IT {'total': 1700, 'count': 2, 'average': 850.0}
# HR {'total': 1500, 'count': 2, 'average': 750.0}

import csv
with open("transactions.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        if dept not in result:
            result[dept] = {
                "total": 0,
                "count": 0
            }
        result[dept]["total"] += amount
        result[dept]["count"] += 1
    for dept in result:
        result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
        print(dept, result[dept])

# Day 17 - Test 4

# department,amount,budget
# IT,1200,1000
# HR,700,900
# IT,500,1000
# HR,400,900

# You have a CSV file called expenses.csv.
# 1. Read the CSV file.
# 2. Calculate the total expenses for each department.
# 3. Calculate the total budget for each department.
# 4. Identify departments where total expenses exceed total budget.
# 5. Print the department name and its total expenses.

# Expected output:
# IT 1700

import csv
with open("expenses.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        budget = int(row["budget"])
        if dept not in result:
            result[dept] = {
                "expenses": 0,
                "budget": 0
            }
        result[dept]["expenses"] += amount
        result[dept]["budget"] += budget
    for dept in result:
        if result[dept]["expenses"] > result[dept]["budget"]:
            print(dept, result[dept]["expenses"])

# Day 17 - Test 5

# department,status,amount
# IT,paid,1200
# HR,unpaid,800
# IT,unpaid,500
# HR,paid,700
# IT,paid,300
# HR,unpaid,200

# You have a CSV file called invoices.csv.
# 1. Read the CSV file using csv.DictReader.
# 2. Calculate the total paid amount for each department.
# 3. Calculate the total unpaid amount for each department.
# 4. Count the number of unpaid invoices for each department.
# 5. Print the results for each department.

# Expected output:
# IT {'paid': 1500, 'unpaid': 500, 'unpaid_count': 1}
# HR {'paid': 700, 'unpaid': 1000, 'unpaid_count': 2}

import csv
with open("invoices.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        if dept not in result:
            result[dept] = {
                "paid": 0,
                "unpaid": 0,
                "unpaid_count": 0
            }
        if row["status"] == "paid":
            result[dept]["paid"] += amount
        if row["status"] == "unpaid":
            result[dept]["unpaid"] += amount
            result[dept]["unpaid_count"] += 1
    for dept in result:
        print(dept, result[dept])