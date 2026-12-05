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