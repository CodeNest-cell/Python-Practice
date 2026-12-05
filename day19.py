# Day 19 - CSV Data Analysis

# sales.csv:
# employee,department,sales
# Alice,IT,5000
# Bob,HR,3000
# Charlie,IT,7000
# David,HR,4000
# Emma,Finance,6000

# total sales, average sales of each department

import csv
result = {}
with open("sales.csv", "r") as file:
    reader = csv.DictReader(file)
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
for dept, data in result.items():
    average = data["total"] / data["count"]
    print(dept, data["total"], average)

# Day 19 - Practice 1

# sales2.csv:
# employee,department,sales
# Alice,IT,5000
# Bob,HR,3000
# Charlie,IT,7000
# David,HR,4000
# Emma,Finance,6000
# Frank,IT,8000

# 1. Read the CSV file using csv.DictReader().
# 2. Calculate total sales for each department.
# 3. Count the number of employees in each department.
# 4. Calculate the average sales for each department.
# 5. Store the results in a nested dictionary.

import csv
result = {}
with open("sales2.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        dept = row["department"]
        sales = int(row["sales"])
        if dept not in result:
            result[dept] = {
                "total": 0,
                "count": 0,
            }
        result[dept]["total"] += sales
        result[dept]["count"] += 1
    for dept, data in result.items():
        data["average"] = round(data["total"] / data["count"],2)
    print(result)

# Day 19 - Practice 2

# sales2.csv:
# employee,department,sales
# Alice,IT,5000
# Bob,HR,3000
# Charlie,IT,7000
# David,HR,4000
# Emma,Finance,6000
# Frank,IT,8000

# Using the same sales2.csv file:
# 1. Calculate total sales for each department.
# 2. Calculate average sales for each department.
# 3. Create a new dictionary called high_performing.
# 4. Include only departments with an average sales greater than 5,000.

import csv
departments = {}
with open("sales2.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        dept = row["department"]
        sales = int(row["sales"])
        if dept not in departments:
            departments[dept] = {
                "total_sales": 0,
                "count": 0
            }
        departments[dept]["total_sales"] += sales
        departments[dept]["count"] += 1
    for dept, data in departments.items():
        data["average"] = round(departments[dept]["total_sales"] / departments[dept]["count"], 2)
    high_performing = {}
    for dept, data in departments.items():
        if data["average"] > 5000:
            high_performing[dept] = data.copy()
    print(high_performing)

# Day 19 - Practice 3

# Continue using your departments and high_performing dictionaries.
# Write Python code to save high_performing into a new CSV file named high_performing.csv.
# Use csv.DictWriter().
# Create these columns:
# - department
# - total_sales
# - count
# - average
# Write the column headers.
# Write each department's data as a separate row.

# departments= {'IT': {'total_sales': 20000, 'count': 3, 'average': 6666.67}, 
#               'HR': {'total_sales': 7000, 'count': 2, 'average': 3500.0}, 
#               'Finance': {'total_sales': 6000, 'count': 1, 'average': 6000.0}}
# high_performing= {'IT': {'total_sales': 20000, 'count': 3, 'average': 6666.67}, 
#                   'Finance': {'total_sales': 6000, 'count': 1, 'average': 6000.0}}

import csv
rows = []
for dept, data in high_performing.items():
    rows.append({
        "department": dept,
        "total_sales": data["total_sales"],
        "count": data["count"],
        "average": data["average"]
    })
with open("high_performing.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["department", "total_sales", "count", "average"]
    )
    writer.writeheader()
    writer.writerows(rows)