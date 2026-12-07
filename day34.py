# Day 34 - Practice 1

# orders.csv
# order_id,department,amount,status
# 1,IT,250,paid
# 2,HR,180,unpaid
# 3,IT,320,paid
# 4,Sales,150,paid
# 5,HR,400,unpaid
# 6,Sales,270,paid
# 7,IT,200,unpaid

# Calculate the total paid amount for each department.

# Calculate the number of paid orders for each department.

# Save the results into a new CSV file named department_summary.csv.

# Expected output in department_summary.csv:
# department,total_paid,paid_orders
# IT,570,2
# HR,0,0
# Sales,420,2

import csv
with open("orders.csv", "r") as file:
    reader = csv.DictReader(file)
    department_summary = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        if dept not in department_summary:
            department_summary[dept] = {
                "total_paid": 0,
                "paid_orders": 0
            }
        if row["status"] == "paid":
            department_summary[dept]["total_paid"] += amount
            department_summary[dept]["paid_orders"] += 1
    result = []
    for dept, data in department_summary.items():
        result.append({
            "department": dept,
            "total_paid": data["total_paid"],
            "paid_orders": data["paid_orders"]
        })
with open("department_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_paid", "paid_orders"]
    )
    writer.writeheader()
    writer.writerows(result)

# Day 34 - Practice 2

# orders.csv
# order_id,department,amount,status
# 1,IT,250,paid
# 2,HR,180,unpaid
# 3,IT,320,paid
# 4,Sales,150,paid
# 5,HR,400,unpaid
# 6,Sales,270,paid
# 7,IT,200,unpaid

# Read orders.csv.

# Calculate the following for each department:
# 1. Total amount of all orders.
# 2. Total amount of paid orders.
# 3. Total amount of unpaid orders.
# 4. Number of all orders.

# Save the results into department_analysis.csv.

# Expected output:
# department,total_amount,paid_amount,unpaid_amount,order_count
# IT,770,570,200,3
# HR,580,0,580,2
# Sales,420,420,0,2

import csv
with open("orders.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        if dept not in result:
            result[dept] = {
                "total_amount": 0,
                "paid_amount": 0,
                "unpaid_amount": 0,
                "order_count": 0
            }
        result[dept]["total_amount"] += amount
        result[dept]["order_count"] += 1
        if row["status"] == "paid":
            result[dept]["paid_amount"] += amount
        else:
            result[dept]["unpaid_amount"] += amount
    answer = []
    for x, data in result.items():
        answer.append({
            "department": x,
            "total_amount": data["total_amount"],
            "paid_amount": data["paid_amount"],
            "unpaid_amount": data["unpaid_amount"],
            "order_count": data["order_count"]
        })
with open("department_analysis2.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_amount", "paid_amount", "unpaid_amount", "order_count"]
    )
    writer.writeheader()
    writer.writerows(answer)

# Day 34 - Test Question 1

# employees15.csv
# employee,department,salary
# Alex,IT,5000
# Sarah,HR,4000
# John,IT,6000
# Emma,HR,4500
# David,Sales,5500

# Read employees15.csv using DictReader.
# Calculate the total salary for each department.
# Save the results into department_salary.csv using DictWriter.

# Expected output:
# department,total_salary
# IT,11000
# HR,8500
# Sales,5500

import csv
with open("employees15.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])
        if dept not in result:
            result[dept] = 0
        result[dept] += salary
    answer = []
    for x, data in result.items():
        answer.append({
            "department": x,
            "total_salary": data
        })
with open("department_salary.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_salary"]
    )
    writer.writeheader()
    writer.writerows(answer)

# Day 34 - Test Question 2

# transactions5.csv
# transaction_id,category,amount,status
# 1,Food,120,completed
# 2,Transport,50,pending
# 3,Food,80,completed
# 4,Shopping,200,completed
# 5,Transport,30,completed
# 6,Food,60,pending
# 7,Shopping,100,pending

# Read transactions5.csv using DictReader.

# Calculate the following for each category:
# 1. Total amount of all transactions.
# 2. Total amount of completed transactions.
# 3. Number of completed transactions.

# Save the results into category_summary.csv using DictWriter.

# Expected output:
# category,total_amount,completed_amount,completed_count
# Food,260,200,2
# Transport,80,30,1
# Shopping,300,200,1

import csv
with open("transactions5.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        category = row["category"]
        amount = int(row["amount"])
        if category not in result:
            result[category] = {
                "total_amount": 0,
                "completed_amount": 0,
                "completed_count": 0
            }
        result[category]["total_amount"] += amount
        if row["status"] == "completed":
            result[category]["completed_amount"] += amount
            result[category]["completed_count"] += 1
    answer = []
    for x, data in result.items():
        answer.append({
            "category": x,
            "total_amount": data["total_amount"],
            "completed_amount": data["completed_amount"],
            "completed_count": data["completed_count"]
        })
with open("category_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["category", "total_amount", "completed_amount", "completed_count"]
    )
    writer.writeheader()
    writer.writerows(answer)

# Day 34 - Test Question 3

# employees16.csv
# employee,department,salary,performance
# Alex,IT,5000,85
# Sarah,HR,4000,92
# John,IT,6000,75
# Emma,HR,4500,88
# David,Sales,5500,95
# Lisa,Sales,4800,80
# Mark,IT,4500,90

# Read employees16.csv using DictReader.

# Calculate the following for each department:
# 1. Total salary of all employees.
# 2. Average performance score.
# 3. Number of employees with performance >= 85.

# Save the results into department_performance.csv using DictWriter.

# Expected output:
# department,total_salary,average_performance,high_performers
# IT,15500,83.33,2
# HR,8500,90.0,2
# Sales,10300,87.5,2

import csv
with open("employees16.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])
        performance = int(row["performance"])
        if dept not in result:
            result[dept] = {
                "total_salary": 0,
                "count": 0,
                "total_performance": 0,
                "85_count": 0
            }
        result[dept]["total_salary"] += salary
        result[dept]["count"] += 1
        result[dept]["total_performance"] += performance
        if performance >= 85:
            result[dept]["85_count"] += 1
    answer = []
    for x, data in result.items():
        answer.append({
            "department": x,
            "total_salary": data["total_salary"],
            "average_performance": data["total_performance"] / data["count"],
            "high_performers": data["85_count"]
        })
with open("department_performance.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_salary", "average_performance", "high_performers"]
    )
    writer.writeheader()
    writer.writerows(answer)


# Day 34 - Test Question 4

# invoices2.csv
# invoice_id,department,amount,days_overdue,status
# 1,IT,500,10,paid
# 2,HR,300,25,unpaid
# 3,IT,700,5,unpaid
# 4,Sales,400,0,paid
# 5,HR,600,15,paid
# 6,Sales,800,30,unpaid
# 7,IT,200,20,paid

# Read invoices.csv using DictReader.

# Calculate the following for each department:
# 1. Total invoice amount.
# 2. Total amount of unpaid invoices.
# 3. Number of unpaid invoices.
# 4. Average days overdue of all invoices.

# Save the results into invoice_summary.csv using DictWriter.

# Expected output:
# department,total_amount,unpaid_amount,unpaid_count,average_days_overdue
# IT,1400,700,1,11.67
# HR,900,300,1,20.0
# Sales,1200,800,1,15.0

import csv
with open("invoices2.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        dept = row["department"]
        amount = int(row["amount"])
        days_overdue = int(row["days_overdue"])
        if dept not in result:
            result[dept] = {
                "total_amount": 0,
                "unpaid_amount": 0,
                "unpaid_count": 0,
                "total_days_overdue": 0,
                "count": 0
            }
        result[dept]["total_amount"] += amount
        result[dept]["total_days_overdue"] += days_overdue
        result[dept]["count"] += 1
        if row["status"] == "unpaid":
            result[dept]["unpaid_amount"] += amount
            result[dept]["unpaid_count"] += 1
    answer = []
    for x, data in result.items():
        answer.append({
            "department": x,
            "total_amount": data["total_amount"],
            "unpaid_amount": data["unpaid_amount"],
            "unpaid_count": data["unpaid_count"],
            "average_days_overdue": data["total_days_overdue"] / data["count"]
        })
with open("invoice_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_amount", "unpaid_amount", "unpaid_count", "average_days_overdue"]
    )
    writer.writeheader()
    writer.writerows(answer)

# Day 34 - Test Question 5

# sales4.csv
# sale_id,employee,department,amount
# 1,Alex,IT,500
# 2,Sarah,HR,300
# 3,Alex,IT,700
# 4,John,Sales,400
# 5,Sarah,HR,600
# 6,Alex,IT,200
# 7,John,Sales,800
# 8,Emma,HR,500

# Read sales.csv using DictReader.

# Calculate the following for each employee:
# 1. Total sales amount.
# 2. Number of sales.
# 3. Average sales amount.

# Save the results into employee_sales.csv using DictWriter.

# Expected output:
# employee,total_sales,sale_count,average_sale
# Alex,1400,3,466.67
# Sarah,900,2,450.0
# John,1200,2,600.0
# Emma,500,1,500.0

import csv
with open("sales4.csv", "r") as file:
    reader = csv.DictReader(file)
    result = {}
    for row in reader:
        employee = row["employee"]
        amount = int(row["amount"])
        if employee not in result:
            result[employee] = {
                "total_sales": 0,
                "sale_count": 0
            }
        result[employee]["total_sales"] += amount
        result[employee]["sale_count"] += 1
    answer = []
    for x, data in result.items():
        answer.append({
            "employee": x,
            "total_sales": data["total_sales"],
            "sale_count": data["sale_count"],
            "average_sale": data["total_sales"] / data["sale_count"]
        })
with open("employee_sales.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["employee", "total_sales", "sale_count", "average_sale"]
    )
    writer.writeheader()
    writer.writerows(answer)