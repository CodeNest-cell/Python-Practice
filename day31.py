employees = [
    {"name": "Alice", "department": "IT", "salary": 75000},
    {"name": "Bob", "department": "HR", "salary": 60000},
    {"name": "Charlie", "department": "IT", "salary": 85000},
    {"name": "David", "department": "Finance", "salary": 70000},
    {"name": "Emma", "department": "HR", "salary": 65000}
]

# Day 31 - Practice 1

# employees2.csv
# name,department,salary
# Alice,IT,75000
# Bob,HR,60000
# Charlie,IT,85000
# David,Finance,70000
# Emma,HR,65000

# Calculate the total salary for each department.
# Store the results in a dictionary named department_totals.

# Expected output:
# {
#     "IT": 160000,
#     "HR": 125000,
#     "Finance": 70000
# }

import csv
with open("employees2.csv", "r") as file:
    reader = csv.DictReader(file)
    department_totals = {}
    for row in reader:
        salary = int(row["salary"])
        dept = row["department"]
        if dept not in department_totals:
            department_totals[dept] = 0
        department_totals[dept] += salary
    print(department_totals)

# Day 31 - Practice 2

# employees3.csv
# name,department,salary
# Alice,IT,75000
# Bob,HR,60000
# Charlie,IT,85000
# David,Finance,70000
# Emma,HR,65000
# Frank,Finance,80000

# Calculate the total salary, employee count, and average salary
# for each department.
# Store the results in a nested dictionary named department_stats.

# Expected output:
# {
#     "IT": {
#         "total_salary": 160000,
#         "employee_count": 2,
#         "average_salary": 80000
#     },
#     "HR": {
#         "total_salary": 125000,
#         "employee_count": 2,
#         "average_salary": 62500
#     },
#     "Finance": {
#         "total_salary": 150000,
#         "employee_count": 2,
#         "average_salary": 75000
#     }
# }

import csv
with open("employees3.csv", "r") as file:
    reader = csv.DictReader(file)
    department_stats = {}
    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])
        if dept not in department_stats:
            department_stats[dept] = {
                "total_salary": 0,
                "employee_count": 0
            }
        department_stats[dept]["total_salary"] += salary
        department_stats[dept]["employee_count"] += 1
    for dept in department_stats:
        department_stats[dept]["average_salary"] = department_stats[dept]["total_salary"] / department_stats[dept]["employee_count"]
    print(department_stats)

# Day 31 - Practice 3

# transactions2.csv
# transaction_id,department,amount,status
# T001,IT,500,Approved
# T002,HR,300,Rejected
# T003,IT,700,Approved
# T004,Finance,900,Approved
# T005,HR,400,Approved
# T006,Finance,600,Rejected
# T007,IT,200,Rejected
# T008,HR,500,Approved

# Calculate the following for each department:
# 1. Total approved amount
# 2. Number of approved transactions
# 3. Total rejected amount
#
# Store the results in a nested dictionary named department_stats.

# Expected output:
# {
#     "IT": {
#         "approved_amount": 1200,
#         "approved_count": 2,
#         "rejected_amount": 200
#     },
#     "HR": {
#         "approved_amount": 900,
#         "approved_count": 2,
#         "rejected_amount": 300
#     },
#     "Finance": {
#         "approved_amount": 900,
#         "approved_count": 1,
#         "rejected_amount": 600
#     }
# }

import csv
with open("transactions2.csv", "r") as file:
    reader = csv.DictReader(file)
    department_stats = {}
    for row in reader:
        amount = int(row["amount"])
        dept = row["department"]
        if dept not in department_stats:
            department_stats[dept] = {
                "approved_amount": 0,
                "approved_count": 0,
                "rejected_amount": 0
            }
        if row["status"] == "Approved":
            department_stats[dept]["approved_amount"] += amount
            department_stats[dept]["approved_count"] += 1
        if row["status"] == "Rejected":
            department_stats[dept]["rejected_amount"] += amount
    print(department_stats)

# Day 31 - Practice 4

# transactions3.csv
# transaction_id,department,amount,status
# T001,IT,500,Approved
# T002,HR,300,Rejected
# T003,IT,700,Approved
# T004,Finance,900,Approved
# T005,HR,400,Approved
# T006,Finance,600,Rejected
# T007,IT,200,Rejected
# T008,HR,500,Approved

# Calculate the following for each department:
# 1. Total number of transactions
# 2. Number of approved transactions
# 3. Approval rate (percentage)
#
# Approval rate = (approved transactions / total transactions) * 100
#
# Store the results in a nested dictionary named department_stats.

# Expected output:
# {
#     "IT": {
#         "total_count": 3,
#         "approved_count": 2,
#         "approval_rate": 66.67
#     },
#     "HR": {
#         "total_count": 3,
#         "approved_count": 2,
#         "approval_rate": 66.67
#     },
#     "Finance": {
#         "total_count": 2,
#         "approved_count": 1,
#         "approval_rate": 50.0
#     }
# }

import csv
with open("transactions3.csv", "r") as file:
    reader = csv.DictReader(file)
    department_stats = {}
    for row in reader:
        amount = int(row["amount"])
        dept = row["department"]
        if dept not in department_stats:
            department_stats[dept] = {
                "total_count": 0,
                "approved_count": 0
            }
        department_stats[dept]["total_count"] += 1
        if row["status"] == "Approved":
            department_stats[dept]["approved_count"] += 1
    for dept in department_stats:
        department_stats[dept]["approval_rate"] = department_stats[dept]["approved_count"] / department_stats[dept]["total_count"] * 100
    print(department_stats)

# Day 31 - Practice 5

# expenses2.csv
# department,category,amount
# IT,Software,500
# HR,Training,300
# IT,Hardware,1200
# Finance,Software,700
# HR,Recruitment,400
# IT,Software,800
# Finance,Hardware,600
# HR,Training,500

# Calculate the total expense for each department and category.
# Store the results in a nested dictionary named expense_summary.

# Expected output:
# {
#     "IT": {
#         "Software": 1300,
#         "Hardware": 1200
#     },
#     "HR": {
#         "Training": 800,
#         "Recruitment": 400
#     },
#     "Finance": {
#         "Software": 700,
#         "Hardware": 600
#     }
# }

import csv
with open("expenses2.csv", "r") as file:
    reader = csv.DictReader(file)
    expense_summary = {}
    for row in reader:
        amount = int(row["amount"])
        category = row["category"]
        dept = row["department"]
        if dept not in expense_summary:
            expense_summary[dept] = {
                "Software": 0,
                "Training": 0,
                "Hardware": 0,
                "Recruitment": 0
            }
        expense_summary[dept][category] += amount
    print(expense_summary)

# Day 31 - Practice 6

# expenses3.csv
# department,category,amount
# IT,Software,500
# HR,Training,300
# IT,Hardware,1200
# Finance,Software,700
# HR,Recruitment,400
# IT,Software,800
# Finance,Hardware,600
# HR,Training,500

# Calculate the total expense for each department and category.
# Then find the category with the highest total expense
# for each department.

# Store the results in a dictionary named highest_expenses.

# Expected output:
# {
#     "IT": {
#         "category": "Hardware",
#         "amount": 1200
#     },
#     "HR": {
#         "category": "Training",
#         "amount": 800
#     },
#     "Finance": {
#         "category": "Software",
#         "amount": 700
#     }
# }

import csv
with open("expenses3.csv", "r") as file:
    reader = csv.DictReader(file)
    expense_summary = {}
    for row in reader:
        amount = int(row["amount"])
        dept = row["department"]
        category = row["category"]
        if dept not in expense_summary:
            expense_summary[dept] = {
                "Software": 0,
                "Training": 0,
                "Hardware": 0,
                "Recruitment": 0
            }
        expense_summary[dept][category] += amount
    highest_expenses = {}
    for dept in expense_summary:
        largest_category = max(expense_summary[dept], key=lambda x: expense_summary[dept][x])
        highest_expenses[dept] = {
            "category": largest_category,
            "amount": expense_summary[dept][largest_category]
        }
    print(highest_expenses)

# Day 31 - Test 1

# sales3.csv
# department,amount
# IT,500
# HR,300
# IT,700
# HR,400
# Finance,600

# Calculate the total sales for each department.
# Read the data using csv.DictReader.
# Store the results in a dictionary named department_totals.

# Expected output:
# {
#     "IT": 1200,
#     "HR": 700,
#     "Finance": 600
# }

# Day 31 - Test 2

# transactions4.csv
# department,status,amount
# IT,Approved,500
# HR,Rejected,300
# IT,Approved,700
# HR,Approved,400
# Finance,Rejected,600
# IT,Rejected,200

# Read the data using csv.DictReader.
# Calculate the total approved amount for each department.
# Store the results in a dictionary named approved_totals.

# Expected output:
# {
#     "IT": 1200,
#     "HR": 400,
#     "Finance": 0
# }


import csv
with open("transactions4.csv", "r") as file:
    reader = csv.DictReader(file)
    approved_totals = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        if dept not in approved_totals:
            approved_totals[dept] = 0
        if row["status"] == "Approved":
            approved_totals[dept] += amount
    print(approved_totals)

# Day 31 - Test 3

# employees4.csv
# department,salary
# IT,80000
# HR,60000
# IT,90000
# HR,70000
# Finance,75000

import csv
with open("employees4.csv", "r") as file:
    reader = csv.DictReader(file)
    department_summary = {}
    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])
        if dept not in department_summary:
            department_summary[dept] = {
                "total": 0,
                "count": 0
            }
        department_summary[dept]["total"] += salary
        department_summary[dept]["count"] += 1
    for dept in department_summary:
        department_summary[dept]["average"] = department_summary[dept]["total"] / department_summary[dept]["count"]
    print(department_summary)

# Read the data using csv.DictReader.
# Calculate the total salary and employee count for each department.
# Then calculate the average salary for each department.
# Store the results in a nested dictionary named department_summary.

# Expected output:
# {
#     "IT": {"total": 170000, "count": 2, "average": 85000},
#     "HR": {"total": 130000, "count": 2, "average": 65000},
#     "Finance": {"total": 75000, "count": 1, "average": 75000}
# }

# Day 31 - Test 4

# expenses4.csv
# department,category,amount
# IT,Software,500
# HR,Training,300
# IT,Hardware,700
# HR,Software,200
# IT,Software,400
# HR,Training,100

# Read the data using csv.DictReader.
# Calculate the total expense for each category within each department.
# Store the results in a nested dictionary named expense_summary.

# Expected output:
# {
#     "IT": {
#         "Software": 900,
#         "Hardware": 700
#     },
#     "HR": {
#         "Training": 400,
#         "Software": 200
#     }
# }

import csv
with open("expenses4.csv", "r") as file:
    reader = csv.DictReader(file)
    expense_summary = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        category = row["category"]
        if dept not in expense_summary:
            expense_summary[dept] = {
                "Software": 0,
                "Training": 0,
                "Hardware": 0
            }
        expense_summary[dept][category] += amount
    print(expense_summary)

# Day 31 - Test 5

# expenses5.csv
# department,category,amount
# IT,Software,500
# IT,Hardware,700
# IT,Software,400
# HR,Training,300
# HR,Software,200
# HR,Training,100   

# Read the data using csv.DictReader.
# First, calculate the total expense for each category within each department.
# Then, find the category with the highest total expense in each department.
# Store the results in a dictionary named highest_expense.

# Expected output:
# {
#     "IT": {"category": "Software", "amount": 900},
#     "HR": {"category": "Training", "amount": 400}
# }

import csv
with open("expenses5.csv", "r") as file:
    reader = csv.DictReader(file)
    category_total = {}
    for row in reader:
        dept = row["department"]
        category = row["category"]
        amount = int(row["amount"])
        if dept not in category_total:
            category_total[dept] = {
                "Software": 0,
                "Hardware": 0,
                "Training": 0
            }
        category_total[dept][category] += amount
    highest_expense = {}
    for dept in category_total:
        largest_category = max(category_total[dept], key=lambda x: category_total[dept][x])
        highest_expense[dept] = {
            "category": largest_category,
            "amount": category_total[dept][largest_category]
        }
    print(highest_expense) 