# Day 18 - Writing CSV Files

# Day 18 - Practice 1

# You are given the following data:

department_data = [
    {"department": "IT", "total": 80000, "count": 4},
    {"department": "HR", "total": 60000, "count": 3},
    {"department": "Finance", "total": 90000, "count": 5}
]

# Create a CSV file named "department_report.csv".
# Include three columns: department, total, and count.
# Write the column headers.
# Write all three records into the CSV file.

import csv
department_data = [
    {"department": "IT", "total": 80000, "count": 4},
    {"department": "HR", "total": 60000, "count": 3},
    {"department": "Finance", "total": 90000, "count": 5}
]
with open("department_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total", "count"]
    )
    writer.writeheader()
    writer.writerows(department_data)

# Day 17 - Practice 2

# You are given the following data:

employees = [
    {"name": "Alex", "department": "IT", "salary": 80000},
    {"name": "Ben", "department": "HR", "salary": 60000},
    {"name": "Chris", "department": "IT", "salary": 90000},
    {"name": "David", "department": "HR", "salary": 70000},
    {"name": "Emma", "department": "Finance", "salary": 75000}
]

# 1. Calculate the total salary for each department.
# 2. Store the results in a dictionary.
# 3. Write the results into "department_totals.csv".
# 4. The CSV must contain two columns: department and total_salary.
    
import csv
employees = [
    {"name": "Alex", "department": "IT", "salary": 80000},
    {"name": "Ben", "department": "HR", "salary": 60000},
    {"name": "Chris", "department": "IT", "salary": 90000},
    {"name": "David", "department": "HR", "salary": 70000},
    {"name": "Emma", "department": "Finance", "salary": 75000}
]
result = {}
for employee in employees:
    dept = employee["department"]
    salary = employee["salary"]
    if dept not in result:
        result[dept] = 0
    result[dept] += salary
rows = []
for dept, total in result.items():
    rows.append({
        "department": dept,
        "total_salary": total
    })
with open("department_totals.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_salary"]
    )
    writer.writeheader()
    writer.writerows(rows)

# Day 17 - Practice 3

# You are given the following data:

invoices = [
    {"department": "IT", "amount": 5000, "status": "paid"},
    {"department": "IT", "amount": 3000, "status": "unpaid"},
    {"department": "HR", "amount": 2000, "status": "paid"},
    {"department": "HR", "amount": 4000, "status": "unpaid"},
    {"department": "IT", "amount": 1000, "status": "paid"},
    {"department": "Finance", "amount": 6000, "status": "unpaid"}
]

# 1. Calculate the total paid amount for each department.
# 2. Calculate the total unpaid amount for each department.
# 3. Count the number of unpaid invoices for each department.
# 4. Save the results into "invoice_report.csv".

import csv
invoices = [
    {"department": "IT", "amount": 5000, "status": "paid"},
    {"department": "IT", "amount": 3000, "status": "unpaid"},
    {"department": "HR", "amount": 2000, "status": "paid"},
    {"department": "HR", "amount": 4000, "status": "unpaid"},
    {"department": "IT", "amount": 1000, "status": "paid"},
    {"department": "Finance", "amount": 6000, "status": "unpaid"}
]
departments = {}
for invoice in invoices:
    dept = invoice["department"]
    if dept not in departments:
        departments[dept] = {
            "paid": 0,
            "unpaid": 0,
            "unpaid_number": 0
        }
    if invoice["status"] == "paid":
        departments[dept]["paid"] += invoice["amount"]
    if invoice["status"] == "unpaid":
        departments[dept]["unpaid"] += invoice["amount"]
        departments[dept]["unpaid_number"] += 1
rows = []
for dept, data in departments.items():
    rows.append({
        "department": dept,
        "paid": data["paid"],
        "unpaid": data["unpaid"],
        "unpaid_number": data["unpaid_number"]
    })

with open("invoicereport.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "paid", "unpaid", "unpaid_number"]
    )
    writer.writeheader()
    writer.writerows(rows)

# Day 18 - Test 1

# You are given the following data:

sales = [
    {"product": "Laptop", "revenue": 5000},
    {"product": "Phone", "revenue": 3000},
    {"product": "Tablet", "revenue": 2000}
]

# Create a CSV file named "sales_report.csv".
# Include the columns product and revenue.
# Write the headers.
# Write all records into the CSV file.

import csv
sales = [
    {"product": "Laptop", "revenue": 5000},
    {"product": "Phone", "revenue": 3000},
    {"product": "Tablet", "revenue": 2000}
]
with open("sales_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["product", "revenue"]
    )
    writer.writeheader()
    writer.writerows(sales)

# Day 18 - Test 2

employees = [
    {"name": "Alex", "department": "IT", "salary": 80000},
    {"name": "Ben", "department": "HR", "salary": 60000},
    {"name": "Chris", "department": "IT", "salary": 90000},
    {"name": "David", "department": "HR", "salary": 70000}
]

# 1. Calculate the total salary for each department.
# 2. Store the results in a dictionary.
# 3. Export the results to "salary_report.csv".
# 4. The CSV must contain department and total_salary.

import csv
employees = [
    {"name": "Alex", "department": "IT", "salary": 80000},
    {"name": "Ben", "department": "HR", "salary": 60000},
    {"name": "Chris", "department": "IT", "salary": 90000},
    {"name": "David", "department": "HR", "salary": 70000}
]
departments = {}
for employee in employees:
    dept = employee["department"]
    if dept not in departments:
        departments[dept] = 0
    departments[dept] += employee["salary"]
rows = []
for dept, total in departments.items():
    rows.append(
        {"department": dept,
         "total_salary": total}
    )
with open("salary_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_salary"]
    )
    writer.writeheader()
    writer.writerows(rows)

# Day 18 - Test 3

invoices = [
    {"department": "IT", "amount": 4000, "status": "paid"},
    {"department": "IT", "amount": 2000, "status": "unpaid"},
    {"department": "HR", "amount": 3000, "status": "paid"},
    {"department": "HR", "amount": 1000, "status": "unpaid"},
    {"department": "IT", "amount": 1500, "status": "unpaid"}
]

# Calculate the total paid amount for each department.
# Calculate the total unpaid amount for each department.
# Count the number of unpaid invoices.
# Export the results to "invoice_summary.csv".
# Required CSV columns:
# - department
# - paid_total
# - unpaid_total
# - unpaid_count

import csv
invoices = [
    {"department": "IT", "amount": 4000, "status": "paid"},
    {"department": "IT", "amount": 2000, "status": "unpaid"},
    {"department": "HR", "amount": 3000, "status": "paid"},
    {"department": "HR", "amount": 1000, "status": "unpaid"},
    {"department": "IT", "amount": 1500, "status": "unpaid"}
]
departments = {}
for invoice in invoices:
    dept = invoice["department"]
    if dept not in departments:
        departments[dept] = {
            "paid_total": 0,
            "unpaid_total": 0,
            "unpaid_count": 0
        }
    if invoice["status"] == "paid":
        departments[dept]["paid_total"] += invoice["amount"]
    if invoice["status"] == "unpaid":
        departments[dept]["unpaid_total"] += invoice["amount"]
        departments[dept]["unpaid_count"] += 1
rows = []
for dept, data in departments.items():
    rows.append(
        {"department": dept,
         "paid_total": data["paid_total"],
         "unpaid_total": data["unpaid_total"],
         "unpaid_count": data["unpaid_count"]}
    )
with open("invoice_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "paid_total", "unpaid_total", "unpaid_count"]
    )
    writer.writeheader()
    writer.writerows(rows)

# Day 18 - Test 4

departments = [
    {"department": "IT", "average": 85},
    {"department": "HR", "average": 72},
    {"department": "Finance", "average": 91},
    {"department": "Marketing", "average": 68},
    {"department": "Sales", "average": 88}
]

# 1. Select departments with an average score of 80 or higher.
# 2. Store the selected departments in a new list.
# 3. Export the results to "high_performance.csv".
# 4. Include the columns department and average.

high_average = []
for department in departments:
    if department["average"] >= 80:
        high_average.append(department)

import csv
with open("high_performance.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "average"]
    )
    writer.writeheader()
    writer.writerows(high_average)

# Day 18 - Test 5

transactions = [
    {"department": "IT", "amount": 5000, "status": "paid"},
    {"department": "HR", "amount": 3000, "status": "unpaid"},
    {"department": "IT", "amount": 2000, "status": "unpaid"},
    {"department": "Finance", "amount": 7000, "status": "paid"},
    {"department": "HR", "amount": 4000, "status": "paid"},
    {"department": "IT", "amount": 1000, "status": "paid"}
]

# 1. Calculate the total amount for each department (paid + unpaid).
# 2. Count the total number of transactions for each department.
# 3. Calculate the average transaction amount for each department.
# 4. Export the results to "department_analysis.csv".

# Required columns:
# - department
# - total_amount
# - transaction_count
# - average_amount

import csv
transactions = [
    {"department": "IT", "amount": 5000, "status": "paid"},
    {"department": "HR", "amount": 3000, "status": "unpaid"},
    {"department": "IT", "amount": 2000, "status": "unpaid"},
    {"department": "Finance", "amount": 7000, "status": "paid"},
    {"department": "HR", "amount": 4000, "status": "paid"},
    {"department": "IT", "amount": 1000, "status": "paid"}
]
departments = {}
for transaction in transactions:
    dept = transaction["department"]
    if dept not in departments:
        departments[dept] = {
            "total_amount": 0,
            "transaction_count": 0,
            "average_amount": 0
        }
    departments[dept]["total_amount"] += transaction["amount"]
    departments[dept]["transaction_count"] += 1
    departments[dept]["average_amount"] = departments[dept]["total_amount"] / departments[dept]["transaction_count"]
rows = []
for dept, data in departments.items():
    rows.append(
        {"department": dept,
         "total_amount": data["total_amount"],
         "transaction_count": data["transaction_count"],
         "average_amount" : data["average_amount"]}
    )
with open("department_analysis.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_amount", "transaction_count", "average_amount"]
    )
    writer.writeheader()
    writer.writerows(rows)