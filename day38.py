# Day 38 - Practice 1

import csv
from io import StringIO

csv_data = """employee,department,salary
Alex,IT,75000
Sarah,HR,invalid
John,IT,82000
Emily,Finance,68000
David,HR,
Michael,IT,90000
"""

valid = []
total = 0
reader = csv.DictReader(StringIO(csv_data))
for x in reader:
    try:
        salary = int(x["salary"])
        valid.append(f"{x['employee']} - {salary}")
        total += salary
    except ValueError:
        continue
print(valid)
print(f"Total salary: {total}")

# Task:
# 1. Read each employee record.
# 2. Convert salary into an integer.
# 3. Use try/except to handle invalid or missing salary values.
# 4. Skip records with invalid salaries.
# 5. Store valid employee records in a list.
# 6. Calculate the total salary of valid employees.
# 7. Print the valid employee records and total salary.

# Expected output:
# Valid employees:
# Alex - 75000
# John - 82000
# Emily - 68000
# Michael - 90000
#
# Total salary: 315000

# Day 38 - Practice 2

employees = {
    "Alex": {"department": "IT", "salary": "75000"},
    "Sarah": {"department": "HR", "salary": "invalid"},
    "John": {"department": "IT", "salary": "82000"},
    "Emily": {"department": "Finance", "salary": "68000"},
    "David": {"department": "HR", "salary": "72000"}
}

result = {}
for x, data in employees.items():
    try:
        salary = int(data["salary"])
    except ValueError:
        continue
    dept = data["department"]
    if dept not in result:
        result[dept] = 0
    result[dept] += salary
print(result)

# Task:
# 1. Loop through the employees dictionary.
# 2. Convert each employee's salary into an integer.
# 3. Handle ValueError using try/except.
# 4. Calculate the total salary for each department.
# 5. Skip employees with invalid salaries.
# 6. Print the department totals.

# Expected output:
# IT: 157000
# HR: 72000
# Finance: 68000

# Day 38 - Practice 3

transactions = [
    {"id": 101, "amount": "250"},
    {"id": 102, "amount": "invalid"},
    {"id": 103, "amount": "450"},
    {"id": 104, "amount": "-100"},
    {"id": 105, "amount": "300"},
    {"id": 106, "amount": "invalid"}
]

valid = []
total = 0
for x in transactions:
    try:
        amount = int(x["amount"])
    except ValueError:
        continue
    if amount <= 0:
        continue
    valid.append(amount)
    total += amount
print(f"Valid amounts: {valid}")
print(f"Total: {total}")

# Task:
# 1. Extract all valid transaction amounts.
# 2. Convert amounts into integers.
# 3. Skip invalid amounts using try/except.
# 4. Keep only amounts greater than 0.
# 5. Store the valid amounts in a new list.
# 6. Calculate the total of valid amounts.

# Expected output:
# Valid amounts: [250, 450, 300]
# Total: 1000

# Day 38 - Practice 4

payments = [
    {"customer": "Alex", "amount": "500"},
    {"customer": "Sarah", "amount": "invalid"},
    {"customer": "John", "amount": "750"},
    {"customer": "Emily", "amount": "300"},
    {"customer": "David", "amount": "-100"}
]

def calculate_payment(payments):
    total = 0
    for x in payments:
        try:
            amount = int(x["amount"])
        except ValueError:
            continue
        if amount < 0:
            continue
        total += amount
    return total
total = calculate_payment(payments)
print(f"Total payments: {total}")

# Task:
# 1. Create a function named calculate_payment.
# 2. The function should accept the payments list.
# 3. Convert each amount into an integer.
# 4. Skip invalid and negative amounts.
# 5. Calculate the total valid payment amount.
# 6. Return the total.
# 7. Call the function and print the result.

# Expected output:
# Total payments: 1550

# Day 38 - Practice 5

products = {
    "Laptop": "1200",
    "Mouse": "invalid",
    "Keyboard": "150",
    "Monitor": "350",
    "USB": "-20",
    "Webcam": "80"
}

valid_products = {}
total = 0
count = 0
for x, data in products.items():
    try:
        price = int(data)
    except ValueError:
        continue
    if price <= 0:
        continue
    valid_products[x] = price
    total += price
    count += 1
average = total / count
print(f"Valid products:\n{valid_products}\n\nAverage price: {average}")


# Task:
# 1. Create a new dictionary named valid_products.
# 2. Convert each valid price into an integer.
# 3. Skip invalid prices using try/except.
# 4. Keep only products with prices greater than 0.
# 5. Calculate the average price of valid products.
# 6. Print the dictionary and average price.

# Expected output:
# Valid products:
# {'Laptop': 1200, 'Keyboard': 150, 'Monitor': 350, 'Webcam': 80}
#
# Average price: 445.0

# Day 38 - Test 1

departments = {
    "IT": ["75000", "82000", "invalid", "90000"],
    "HR": ["65000", "invalid", "72000"],
    "Finance": ["invalid", "80000", "85000"]
}

department_totals = {}
for dept, salaries in departments.items():
    total = 0
    count = 0
    for salary in salaries:
        try:
            salary = int(salary)
        except ValueError:
            continue
        total += salary
        count += 1
    average = total / count
    department_totals[dept] = {
        "total": total,
        "average": average
    }
print(department_totals)

# Task:
# 1. Create a dictionary named department_totals.
# 2. Loop through each department and its salaries.
# 3. Convert valid salaries into integers.
# 4. Handle ValueError using try/except.
# 5. Calculate the total salary for each department.
# 6. Calculate the average salary for each department.
# 7. Store each department's total and average in a nested dictionary.

# Expected output:
# {
#     'IT': {'total': 247000, 'average': 82333.33},
#     'HR': {'total': 137000, 'average': 68500.0},
#     'Finance': {'total': 165000, 'average': 82500.0}
# }

# Day 38 - Test 2

sales = {
    "Alex": "1200",
    "Sarah": "invalid",
    "John": "2500",
    "Emily": "1800",
    "David": "-500",
    "Michael": "3000"
}

def calculate_sales(sales):
    total = 0
    count = 0
    for x, data in sales.items():
        try:
            amount = int(data)
        except ValueError:
            continue
        if amount < 0:
            continue
        total += amount
        count += 1
    return total, count

total, count = calculate_sales(sales)

print(f"Total sales: {total}\nValid records: {count}")

# Task:
# 1. Create a function named calculate_sales.
# 2. Accept the sales dictionary as a parameter.
# 3. Convert each sales value into an integer.
# 4. Skip invalid values using try/except.
# 5. Skip negative sales values.
# 6. Calculate the total valid sales.
# 7. Return the total and the number of valid records.
# 8. Print both results.

# Expected output:
# Total sales: 8500
# Valid records: 4

# Day 38 - Test 3

transactions = [
    {"id": 101, "amount": "500", "status": "completed"},
    {"id": 102, "amount": "invalid", "status": "completed"},
    {"id": 103, "amount": "750", "status": "pending"},
    {"id": 104, "amount": "1200", "status": "completed"},
    {"id": 105, "amount": "-200", "status": "completed"},
    {"id": 106, "amount": "900", "status": "completed"}
]

valid_transactions = []
total = 0
for x in transactions:
    if x["status"] == "completed":
        try:
            amount = int(x["amount"])
        except ValueError:
            continue
        if amount < 0:
            continue
        valid_transactions.append({
            "id": x["id"],
            "amount": amount
        })
        total += amount
print(f"Valid transactions:\n{valid_transactions}\n\nTotal: {total}")

# Task:
# 1. Create a new list named valid_transactions.
# 2. Loop through the transactions.
# 3. Only process transactions with status "completed".
# 4. Convert amount into an integer.
# 5. Handle invalid amounts using try/except.
# 6. Skip negative amounts.
# 7. Store valid transaction IDs and amounts in dictionaries.
# 8. Calculate the total valid transaction amount.

# Expected output:
# Valid transactions:
# [
#     {'id': 101, 'amount': 500},
#     {'id': 104, 'amount': 1200},
#     {'id': 106, 'amount': 900}
# ]
#
# Total: 2600

# Day 38 - Test 4

employees = {
    "Alex": {"department": "IT", "salary": "85000"},
    "Sarah": {"department": "HR", "salary": "invalid"},
    "John": {"department": "IT", "salary": "92000"},
    "Emily": {"department": "Finance", "salary": "78000"},
    "David": {"department": "HR", "salary": "65000"},
    "Michael": {"department": "IT", "salary": "-500"}
}

high_earners = {}
total = 0
for x, data in employees.items():
    try:
        salary = int(data["salary"])
    except ValueError:
        continue
    if salary >= 80000:
        high_earners[x] = salary
        total += salary
print(f"{high_earners}\n\nTotal: {total}")

# Task:
# 1. Create a new dictionary named high_earners.
# 2. Loop through the employees dictionary.
# 3. Convert salary values into integers.
# 4. Handle invalid values using try/except.
# 5. Include only employees with salaries greater than or equal to 80000.
# 6. Store employee names and their salaries in high_earners.
# 7. Calculate the total salary of high earners.

# Expected output:
# {'Alex': 85000, 'John': 92000}
#
# Total: 177000

# Day 38 - Test 5

sales_data = {
    "IT": [
        {"employee": "Alex", "sales": "5000"},
        {"employee": "John", "sales": "invalid"},
        {"employee": "Michael", "sales": "7000"}
    ],
    "HR": [
        {"employee": "Sarah", "sales": "3000"},
        {"employee": "Emily", "sales": "4000"}
    ],
    "Finance": [
        {"employee": "David", "sales": "-500"},
        {"employee": "Anna", "sales": "6000"}
    ]
}

def calculate_department_sales(sales_data):
    result = {}
    for x, data in sales_data.items():
        total = 0
        count = 0
        for y in data:
            try:
                sales = int(y["sales"])
            except ValueError:
                continue
            if sales < 0:
                continue
            total += sales
            count += 1
        result[x] = {
            "total": total,
            "count": count
        }
    return result

print(calculate_department_sales(sales_data))


# Task:
# 1. Create a function named calculate_department_sales.
# 2. Accept sales_data as a parameter.
# 3. Loop through each department.
# 4. Convert sales values into integers.
# 5. Handle ValueError using try/except.
# 6. Skip negative sales values.
# 7. Calculate the total sales and valid employee count for each department.
# 8. Store the results in a nested dictionary.
# 9. Return the final dictionary.
# 10. Call the function and print the result.

# Expected output:
# {
#     'IT': {'total': 12000, 'count': 2},
#     'HR': {'total': 7000, 'count': 2},
#     'Finance': {'total': 6000, 'count': 1}
# }