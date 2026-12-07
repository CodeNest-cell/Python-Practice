# Day 33 - Practice 1

import csv
employees = [
    {"name": "Alice", "department": "IT", "salary": 75000},
    {"name": "Bob", "department": "HR", "salary": 65000},
    {"name": "Charlie", "department": "IT", "salary": 80000},
    {"name": "David", "department": "Finance", "salary": 70000}
]
with open("employee_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames = ["name", "department", "salary"]
    )
    writer.writeheader()
    writer.writerows(employees)

# Save the employee data into a CSV file named "employee_report.csv".
# Include the columns: name, department, salary.
# Write the column headers first.
# Write all employee records into the file.

# Day 33 - Practice 2

import csv
employees = [
    {"name": "Alice", "department": "IT", "salary": 75000},
    {"name": "Bob", "department": "HR", "salary": 45000},
    {"name": "Charlie", "department": "IT", "salary": 90000},
    {"name": "David", "department": "Finance", "salary": 55000},
    {"name": "Emma", "department": "HR", "salary": 80000}
]
filtered_employees = []
for x in employees:
    if x["salary"] >= 60000:
        filtered_employees.append(x)
with open("high_salary.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames = ["name", "department", "salary"]
    )
    writer.writeheader()
    writer.writerows(filtered_employees)

# Create a new list containing only employees
# whose salary is greater than or equal to 60000.

# Save the filtered employee data into "high_salary.csv".

# Include the columns: name, department, salary.
# Write the column headers first.
# Write all filtered employee records into the file.

# Day 33 - Practice 3

import csv
sales = [
    {"product": "Laptop", "quantity": 3, "price": 1200},
    {"product": "Mouse", "quantity": 10, "price": 25},
    {"product": "Keyboard", "quantity": 5, "price": 75},
    {"product": "Monitor", "quantity": 2, "price": 300},
    {"product": "Tablet", "quantity": 4, "price": 500}
]
sales_revenue = []
for x in sales:
    total = x["quantity"] * x["price"]
    if total >= 300:
        sales_revenue.append({
            "product": x["product"],
            "quantity": x["quantity"],
            "price": x["price"],
            "total": total
        })
with open("sales_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["product", "quantity", "price", "total"]
    )
    writer.writeheader()
    writer.writerows(sales_revenue)

# Create a new list containing sales records.
# Add a new column called "total".
# Calculate total sales for each product (quantity * price).
# Include only products with total sales greater than or equal to 300.
# Save the results into "sales_report.csv".
# Include the columns: product, quantity, price, total.
# Write the column headers first.
# Write all filtered records into the file.

# Day 33 - Test Question 1

import csv
employees = [
    {"name": "Alice", "department": "IT", "salary": 75000},
    {"name": "Bob", "department": "HR", "salary": 45000},
    {"name": "Charlie", "department": "Finance", "salary": 85000},
    {"name": "David", "department": "IT", "salary": 60000},
    {"name": "Emma", "department": "HR", "salary": 90000}
]
filtered_employees = []
for x in employees:
    if x["salary"] > 65000:
        filtered_employees.append(x)
with open("test_q1.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "department", "salary"]
    )
    writer.writeheader()
    writer.writerows(filtered_employees)

# Create a new list containing only employees
# whose salary is greater than 65000.

# Save the filtered data into "test_q1.csv".

# Include the columns: name, department, salary.
# Write the column headers first.
# Write all filtered employee records into the CSV file.

# Expected CSV Output:
# name,department,salary
# Alice,IT,75000
# Charlie,Finance,85000
# Emma,HR,90000

# Day 33 - Test Question 2

import csv
products = [
    {"product": "Laptop", "quantity": 3, "price": 1200},
    {"product": "Mouse", "quantity": 5, "price": 25},
    {"product": "Monitor", "quantity": 2, "price": 300},
    {"product": "Tablet", "quantity": 4, "price": 500},
    {"product": "Keyboard", "quantity": 6, "price": 75}
]
product_records = []
for x in products:
    total_revenue = x["quantity"] * x["price"]
    if total_revenue > 500:
        product_records.append({
            "product": x["product"],
            "quantity": x["quantity"],
            "price": x["price"],
            "total_revenue": total_revenue
        })
with open("test_q2.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["product", "quantity", "price", "total_revenue"]
    )
    writer.writeheader()
    writer.writerows(product_records)

# Create a new list containing product records.
# Calculate total revenue for each product (quantity * price).
# Add a new column called "total_revenue".
# Include only products with total revenue greater than 500.
# Save the results into "test_q2.csv".
# Include the columns: product, quantity, price, total_revenue.
# Write the column headers first.
# Write all filtered records into the file.

# Expected CSV Output:
# product,quantity,price,total_revenue
# Laptop,3,1200,3600
# Monitor,2,300,600
# Tablet,4,500,2000

# Day 33 - Test Question 3

import csv
transactions = [
    {"id": 101, "department": "IT", "amount": 500},
    {"id": 102, "department": "HR", "amount": 300},
    {"id": 103, "department": "IT", "amount": 700},
    {"id": 104, "department": "Finance", "amount": 400},
    {"id": 105, "department": "HR", "amount": 600}
]
totals = {}
for x in transactions:
    dept = x["department"]
    if dept not in totals:
        totals[dept] = 0
    totals[dept] += x["amount"]
result = []
for x, data in totals.items():
    result.append({
        "department": x,
        "total_amount": data
    })
with open("test_q3.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_amount"]
    )
    writer.writeheader()
    writer.writerows(result)

# Calculate the total transaction amount for each department.
# Store the results in a new list of dictionaries.
# Each dictionary must contain:
# department, total_amount.
# Save the results into "test_q3.csv".
# Write the column headers first.
# Write all department records into the file.

# Expected CSV Output (order may vary):
# department,total_amount
# IT,1200
# HR,900
# Finance,400

# Day 33 - Test Question 4

employees = [
    {"name": "Alex", "department": "IT", "salary": 70000},
    {"name": "Mia", "department": "HR", "salary": 50000},
    {"name": "Noah", "department": "IT", "salary": 80000},
    {"name": "Emma", "department": "HR", "salary": 60000},
    {"name": "Liam", "department": "Finance", "salary": 90000},
    {"name": "Olivia", "department": "Finance", "salary": 70000}
]
average = {}
for x in employees:
    dept = x["department"]
    if dept not in average:
        average[dept] = {
            "total": 0,
            "count": 0
        }
    average[dept]["total"] += x["salary"]
    average[dept]["count"] += 1
for x in average:
    average[x]["average_salary"] = average[x]["total"] / average[x]["count"]
average_salary = []
for x in average:
    if average[x]["average_salary"] >= 65000:
        average_salary.append({
            "department": x,
            "average_salary": average[x]["average_salary"]
        })
with open("test_q4.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "average_salary"]
    )
    writer.writeheader()
    writer.writerows(average_salary)

# Task:
# 1. Calculate the average salary for each department.
# 2. Create a list of dictionaries with department and average_salary.
# 3. Include only departments with an average salary of 65000 or higher.
# 4. Write the results to "test_q4.csv" using csv.DictWriter.
# 5. Include the header.

# Expected output in test_q4.csv:
# department,average_salary
# IT,75000
# Finance,80000

# Day 33 - Test Question 5

orders = [
    {"order_id": 1, "customer": "Alex", "amount": 250, "status": "paid"},
    {"order_id": 2, "customer": "Mia", "amount": 400, "status": "unpaid"},
    {"order_id": 3, "customer": "Noah", "amount": 150, "status": "paid"},
    {"order_id": 4, "customer": "Emma", "amount": 300, "status": "paid"},
    {"order_id": 5, "customer": "Liam", "amount": 500, "status": "unpaid"}
]

result = {}
for x in orders:
    status = x["status"]
    if status not in result:
        result[status] = 0
    result[status] += x["amount"]
status = []
for x, data in result.items():
    status.append({
        "status": x,
        "total_amount": data
    })
with open("test_q5.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["status", "total_amount"]
    )
    writer.writeheader()
    writer.writerows(status)

# Task:
# 1. Calculate the total amount for each payment status.
# 2. Create a list of dictionaries with status and total_amount.
# 3. Write the results to "test_q5.csv" using csv.DictWriter.
# 4. Include the header.

# Expected output in test_q5.csv:
# status,total_amount
# paid,700
# unpaid,900