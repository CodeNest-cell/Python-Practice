# Day 35 - Practice 1

import csv
from io import StringIO

csv_data = """employee,department,sales
Alex,IT,8500
Sarah,HR,6200
John,IT,9200
Emily,Finance,7800
David,HR,5500
Michael,IT,7600
Anna,Finance,9100
"""

reader = csv.DictReader(StringIO(csv_data))

result = []
for row in reader:
    sales = int(row["sales"])
    if sales >= 8000:
        result.append({
            "employee": row["employee"],
            "sales": sales
        })
print(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Find employees whose sales are greater than or equal to 8000.
# 3. Store their names and sales in a list.
# 4. Print the result.

# Expected output:
# [
#     {'employee': 'Alex', 'sales': 8500},
#     {'employee': 'John', 'sales': 9200},
#     {'employee': 'Anna', 'sales': 9100}
# ]


# Day 35 - Practice 2

import csv
from io import StringIO

csv_data = """employee,department,sales
Alex,IT,8500
Sarah,HR,6200
John,IT,9200
Emily,Finance,7800
David,HR,5500
Michael,IT,7600
Anna,Finance,9100
"""

reader = csv.DictReader(StringIO(csv_data))

result = {}
for row in reader:
    dept = row["department"]
    sales = int(row["sales"])
    if dept not in result:
        result[dept] = 0
    result[dept] += sales
print(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Calculate total sales for each department.
# 3. Store the department names and total sales in a dictionary.
# 4. Print the result.

# Expected output:
# {
#     'IT': 25300,
#     'HR': 11700,
#     'Finance': 16900
# }


# Day 35 - Practice 3

import csv
from io import StringIO

csv_data = """employee,department,sales
Alex,IT,8500
Sarah,HR,6200
John,IT,9200
Emily,Finance,7800
David,HR,5500
Michael,IT,7600
Anna,Finance,9100
"""

reader = csv.DictReader(StringIO(csv_data))

result = {}
for row in reader:
    dept = row["department"]
    sales = int(row["sales"])
    if dept not in result:
        result[dept] = {
            "total": 0,
            "count": 0
        }
    result[dept]["total"] += sales
    result[dept]["count"] += 1
answer = {}
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["average"] >= 8000:
        answer[x] = result[x]["average"]
print(answer)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Calculate the average sales for each department.
# 3. Only include departments with average sales >= 8000.
# 4. Store department names and average sales in a dictionary.
# 5. Print the result.

# Expected output:
# {'IT': 8433.33, 'Finance': 8450.0}

# Day 35 - Practice 4

import csv
from io import StringIO

csv_data = """employee,department,sales
Alex,IT,8500
Sarah,HR,6200
John,IT,9200
Emily,Finance,7800
David,HR,5500
Michael,IT,7600
Anna,Finance,9100
"""

reader = csv.DictReader(StringIO(csv_data))
result = []
for row in reader:
    sales = int(row["sales"])
    if sales >= 8000:
        result.append({
            "employee": row["employee"],
            "department": row["department"],
            "sales": sales
        })
with open("high_sales.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["employee", "department", "sales"]
    )
    writer.writeheader()
    writer.writerows(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Find employees whose sales are >= 8000.
# 3. Write their employee names, departments, and sales
#    into a new CSV file called "high_sales.csv".
# 4. Use csv.DictWriter.
# 5. Include the column headers.

# Expected high_sales.csv:
# employee,department,sales
# Alex,IT,8500
# John,IT,9200
# Anna,Finance,9100

# Day 35 - Practice 5

import csv
from io import StringIO

csv_data = """employee,department,sales,target
Alex,IT,8500,8000
Sarah,HR,6200,6500
John,IT,9200,9000
Emily,Finance,7800,7500
David,HR,5500,6000
Michael,IT,7600,8000
Anna,Finance,9100,8500
"""

reader = csv.DictReader(StringIO(csv_data))

result = {}
for row in reader:
    dept = row["department"]
    sales = int(row["sales"])
    target = int(row["target"])
    if dept not in result:
        result[dept] = {
            "total_sales": 0,
            "target_met": 0
        }
    result[dept]["total_sales"] += sales
    if sales >= target:
        result[dept]["target_met"] += 1
print(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Calculate total sales for each department.
# 3. Count how many employees in each department
#    achieved or exceeded their sales target.
# 4. Store the results in a nested dictionary.
# 5. Print the result.

# Expected output:
# {
#     'IT': {'total_sales': 25300, 'target_met': 2},
#     'HR': {'total_sales': 11700, 'target_met': 0},
#     'Finance': {'total_sales': 16900, 'target_met': 2}
# }

# Day 35 - Test Question 1

import csv
from io import StringIO

csv_data = """product,category,revenue
Laptop,Electronics,4500
Desk,Furniture,1200
Phone,Electronics,3200
Chair,Furniture,800
Tablet,Electronics,2800
"""

reader = csv.DictReader(StringIO(csv_data))
result = []
for row in reader:
    revenue = int(row["revenue"])
    if revenue >= 3000:
        result.append({
            "product": row["product"],
            "revenue": revenue
        })
print(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Find products with revenue >= 3000.
# 3. Store their product names and revenue in a list.
# 4. Print the result.

# Expected output:
# [
#     {'product': 'Laptop', 'revenue': 4500},
#     {'product': 'Phone', 'revenue': 3200}
# ]


# Day 35 - Test Question 2

import csv
from io import StringIO

csv_data = """employee,department,salary
Alex,IT,7000
Sarah,HR,5000
John,IT,8000
Emily,HR,6000
Michael,IT,9000
David,HR,5500
"""

reader = csv.DictReader(StringIO(csv_data))
result = {}
for row in reader:
    salary = int(row["salary"])
    dept = row["department"]
    if dept not in result:
        result[dept] = {
            "total_salary": 0,
            "count": 0
        }
    result[dept]["total_salary"] += salary
    result[dept]["count"] += 1
print(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Calculate total salary for each department.
# 3. Count the employees in each department.
# 4. Store both results in a nested dictionary.
# 5. Print the result.

# Expected output:
# {
#     'IT': {'total_salary': 24000, 'count': 3},
#     'HR': {'total_salary': 16500, 'count': 3}
# }

# Day 35 - Test Question 3

import csv
from io import StringIO

csv_data = """student,class,score
Alex,A,85
Sarah,B,70
John,A,95
Emily,B,80
Michael,A,75
David,B,90
"""

reader = csv.DictReader(StringIO(csv_data))
result = {}
for row in reader:
    score = int(row["score"])
    clas = row["class"]
    if clas not in result:
        result[clas] = {
            "total": 0,
            "count": 0
        }
    result[clas]["total"] += score
    result[clas]["count"] += 1
answer = {}
for x in result:
    result[x]["average"] = result[x]["total"] / result[x]["count"]
    if result[x]["average"] >= 80:
        answer[x] = result[x]["average"]
print(answer)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Calculate the average score for each class.
# 3. Only include classes with an average score >= 80.
# 4. Store class names and average scores in a dictionary.
# 5. Print the result.

# Expected output:
# {'A': 85.0, 'B': 80.0}

# Day 35 - Test Question 4

import csv
from io import StringIO

csv_data = """product,category,price
Laptop,Electronics,1200
Desk,Furniture,400
Phone,Electronics,900
Chair,Furniture,250
Tablet,Electronics,700
"""

reader = csv.DictReader(StringIO(csv_data))
result = []
for row in reader:
    price = int(row["price"])
    if price >= 800:
        result.append({
            "product": row["product"],
            "category": row["category"],
            "price": price
        })
with open("expensive_products.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["product", "category", "price"]
    )
    writer.writeheader()
    writer.writerows(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Find products with price >= 800.
# 3. Save their product, category, and price
#    into a new CSV file called "expensive_products.csv".
# 4. Use csv.DictWriter.
# 5. Include the column headers.

# Expected expensive_products.csv:
# product,category,price
# Laptop,Electronics,1200
# Phone,Electronics,900


# Day 35 - Test Question 5

import csv
from io import StringIO

csv_data = """employee,department,sales,target
Alex,IT,8500,8000
Sarah,HR,6200,6500
John,IT,9200,9000
Emily,Finance,7800,7500
David,HR,5500,6000
Michael,IT,7600,8000
Anna,Finance,9100,8500
"""

reader = csv.DictReader(StringIO(csv_data))
result = {}
for row in reader:
    dept = row["department"]
    sales = int(row["sales"])
    target = int(row["target"])
    if dept not in result:
        result[dept] = {
            "total_sales": 0,
            "target_met": 0
        }
    result[dept]["total_sales"] += sales
    if sales >= target:
        result[dept]["target_met"] += 1
print(result)

# Task:
# 1. Read the CSV data using csv.DictReader.
# 2. Calculate total sales for each department.
# 3. Count employees who achieved their sales target.
# 4. Store both results in a nested dictionary.
# 5. Print the result.

# Expected output:
# {
#     'IT': {'total_sales': 25300, 'target_met': 2},
#     'HR': {'total_sales': 11700, 'target_met': 0},
#     'Finance': {'total_sales': 16900, 'target_met': 2}
# }
