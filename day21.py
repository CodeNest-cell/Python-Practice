# Day 21 - Data cleaning & Validation

# Day 21 - Practice 1

sales = [
    {"department": "IT", "amount": "500"},
    {"department": "HR", "amount": ""},
    {"department": "Sales", "amount": "abc"},
    {"department": "", "amount": "300"},
    {"department": "IT", "amount": "700"},
    {"department": "HR", "amount": "400"}
]

# 1. Creates an empty list called valid_sales.
# 2. Loops through all sales records.
# 3. Skips records with an empty department.
# 4. Skips records where amount cannot be converted to a number.
# 5. Adds valid records to valid_sales.
# 6. Prints valid_sales.

valid_sales = []
for sale in sales:
    if sale["department"] == "":
        continue
    try:
        amount = float(sale["amount"])
    except ValueError:
        continue
    valid_sales.append(sale)
print(valid_sales)

# Day 21 - Practice 2

# Using the same sales list, write a program that counts:
# 1. Total number of records.
# 2. Number of valid records.
# 3. Number of records with missing departments.
# 4. Number of records with invalid amounts.
# Print the results.

total_records = 0
valid_records = 0
missing_departments = 0
invalid_amounts = 0

for sale in sales:
    total_records += 1
    if sale["department"] == "":
        missing_departments += 1
        continue
    try:
        float(sale["amount"])
    except ValueError:
        invalid_amounts += 1
        continue
    valid_records += 1
print(total_records)
print(valid_records)
print(missing_departments)
print(invalid_amounts)

# Day 21 - Practice 3

# Skips records with missing departments.
# Skips records with invalid amounts.
# Converts valid amounts to float.
# Calculates total sales for each department.
# Counts valid records for each department.
# Prints the result.

result = {}
for sale in sales:
    dept = sale["department"]
    if dept == "":
        continue
    try:
        amount = float(sale["amount"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = {
            "total_sales": 0,
            "valid_records": 0
        }
    result[dept]["total_sales"] += amount
    result[dept]["valid_records"] += 1

print(result)

# Day 21 - Test 1

employees = [
    {"name": "Alex", "salary": "5000"},
    {"name": "Ben", "salary": ""},
    {"name": "Chris", "salary": "abc"},
    {"name": "Diana", "salary": "6500"},
    {"name": "Eva", "salary": "4000"}
]

# 1. Creates an empty list called valid_employees.
# 2. Skips employees with missing salaries.
# 3. Skips employees with invalid salaries.
# 4. Adds valid employee records to valid_employees.
# 5. Prints the list.

valid_employees = []
for employee in employees:
    if employee["salary"] == "":
        continue
    try:
        salary = float(employee["salary"])
    except ValueError:
        continue
    valid_employees.append(employee)
print(valid_employees)

# Day 21 - Test 2

orders = [
    {"product": "Laptop", "price": "1200"},
    {"product": "Phone", "price": "800"},
    {"product": "", "price": "500"},
    {"product": "Tablet", "price": "abc"},
    {"product": "Monitor", "price": "400"},
    {"product": "Keyboard", "price": ""}
]

# Write a Python program that counts:
# 1. Total records
# 2. Valid records
# 3. Missing product names
# 4. Invalid prices

total_records = 0
valid_records = 0
missing_product = 0
invalid_price = 0
for order in orders:
    total_records += 1
    if order["product"] == "":
        missing_product += 1
        continue
    try: price = float(order["price"])
    except ValueError:
        invalid_price += 1
        continue
    valid_records += 1
print(total_records)
print(valid_records)
print(missing_product)
print(invalid_price)

# Day 21 - Test 3

sales = [
    {"department": "IT", "amount": "500"},
    {"department": "HR", "amount": "300"},
    {"department": "IT", "amount": "700"},
    {"department": "", "amount": "200"},
    {"department": "HR", "amount": "abc"},
    {"department": "Sales", "amount": "900"}
]

# Skips records with missing departments.
# Skips records with invalid amounts.
# Groups valid records by department.
# Calculates total sales and record count for each department.

result = {}
for sale in sales:
    dept = sale["department"]
    if dept == "":
        continue
    try:
        amount = float(sale["amount"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = {
            "total_sales": 0,
            "record_count": 0
        }
    result[dept]["total_sales"] += amount
    result[dept]["record_count"] += 1
print(result)

# Day 21 - Test 4

employees = [
    {"department": "IT", "salary": "5000"},
    {"department": "HR", "salary": "4000"},
    {"department": "IT", "salary": "7000"},
    {"department": "HR", "salary": "abc"},
    {"department": "", "salary": "6000"},
    {"department": "IT", "salary": "6000"}
]

# 1. Skips records with missing departments.
# 2. Skips records with invalid salaries.
# 3. Groups employees by department.
# 4. Calculates total salary and employee count.
# 5. Calculates the average salary for each department.

result = {}
for employee in employees:
    dept = employee["department"]
    if dept == "":
        continue
    try:
        amount = float(employee["salary"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = {
            "total_salary": 0,
            "employee_count": 0
        }
    result[dept]["total_salary"] += amount
    result[dept]["employee_count"] += 1
    result[dept]["average_salary"] = result[dept]["total_salary"] / result[dept]["employee_count"]
print(result)

# Day 21 - Test 5

transactions = [
    {"department": "IT", "amount": "500", "status": "paid"},
    {"department": "HR", "amount": "300", "status": "unpaid"},
    {"department": "IT", "amount": "700", "status": "paid"},
    {"department": "", "amount": "200", "status": "paid"},
    {"department": "HR", "amount": "abc", "status": "paid"},
    {"department": "Sales", "amount": "900", "status": "unpaid"},
    {"department": "IT", "amount": "400", "status": "unpaid"}
]

# 1. Skips records with missing departments.
# 2. Skips records with invalid amounts.
# 3. Groups transactions by department.
# 4. Calculates total amount.
# 5. Calculates paid amount.
# 6. Calculates unpaid amount.
# 7. Counts valid transactions.

result = {}
for transaction in transactions:
    dept = transaction["department"]
    if dept == "":
        continue
    try:
        amount = float(transaction["amount"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = {
            "total_amount": 0,
            "paid_amount": 0,
            "unpaid_amount": 0,
            "valid_transactions": 0
        }
    result[dept]["total_amount"] += amount
    if transaction["status"] == "paid":
        result[dept]["paid_amount"] += amount
    else:
        result[dept]["unpaid_amount"] += amount
    result[dept]["valid_transactions"] += 1

print(result)