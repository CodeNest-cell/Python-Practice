# Day 16 - Practice 1

employees = [
    {"name": "Alice", "department": "IT", "salary": 75000},
    {"name": "Bob", "department": "HR", "salary": 55000},
    {"name": "Charlie", "department": "IT", "salary": 90000},
    {"name": "David", "department": "Sales", "salary": 65000}
]

# Using the employees list above, create a list called result containing employees who:
# - Work in the IT department.
# - Have a salary of at least 80,000.
# Use list comprehension.

result = [employee for employee in employees if employee["department"] == "IT"
          and employee["salary"] >= 80000] 
print(result)

# Day 16 - Practice 2

# Using the employees list, create a list called result containing employees who:
# - Work in either the IT or HR department.
# - Have a salary greater than 60,000.
# Use list comprehension.

result = [employee for employee in employees 
          if (employee["department"] == "IT"
              or employee["department"] == "HR")
          and employee["salary"] > 60000]
print(result)

# Day 16 - Practice 3 

# Using the employees list, create a list called result containing employees who:
# - Do NOT work in the HR department.
# - Have a salary of at least 65,000.
# Use list comprehension and the not operator.

result = [
    employee for employee in employees
          if not employee["department"] == "HR"
          and employee["salary"] >= 65000
]
print(result)

# Day 16 - Practice 4

# Using the employees list, create a list called result that:
# 1. Includes only employees with a salary greater than 60,000.
# 2. Sorts them by salary in descending order.
# 3. Uses sorted() and lambda.

result = [
    employee for employee in employees
    if employee["salary"] > 60000
]
result = sorted(
    result,
    key=lambda x: x["salary"],
    reverse=True
)
print(result)

# Day 16 - Practice 5

sales = [
    {"employee": "Alice", "department": "IT", "sales": 9000},
    {"employee": "Bob", "department": "HR", "sales": 5000},
    {"employee": "Charlie", "department": "IT", "sales": 12000},
    {"employee": "David", "department": "HR", "sales": 7000},
    {"employee": "Emma", "department": "IT", "sales": 11000}
]

# Using the sales list above, create a nested dictionary called result that calculates the following for each department:
# 1. Total sales
# 2. Number of employees
# 3. Average sales
# Use a for loop and nested dictionaries.

result = {}
for sale in sales:
    dept = sale["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "employees": 0,
            "average_sales": 0
        }
    result[dept]["total"] += sale["sales"]
    result[dept]["employees"] += 1
    result[dept]["average_sales"] = result[dept]["total"] / result[dept]["employees"]
print(result)

# Day 16 - Test 1

employees = [
    {"name": "Alice", "department": "IT", "salary": 85000},
    {"name": "Bob", "department": "HR", "salary": 55000},
    {"name": "Charlie", "department": "IT", "salary": 95000},
    {"name": "David", "department": "Sales", "salary": 70000},
    {"name": "Emma", "department": "HR", "salary": 75000},
    {"name": "Frank", "department": "IT", "salary": 65000}
]

# Create a list called result that:
# 1. Includes employees from the IT or HR departments.
# 2. Includes only employees with a salary of at least 70,000.
# 3. Sorts the results by salary in descending order.
# Use list comprehension and sorted() with lambda.

result = [
    employee for employee in employees
    if (employee["department"] == "IT"
    or employee["department"] == "HR")
    and employee["salary"] >= 70000
]
result = sorted(
    result,
    key=lambda x: x["salary"],
    reverse=True
)
print(result)

# Day 16 - Test 2

sales = [
    {"department": "IT", "amount": 9000},
    {"department": "HR", "amount": 5000},
    {"department": "IT", "amount": 12000},
    {"department": "HR", "amount": 7000},
    {"department": "Sales", "amount": 15000},
    {"department": "Sales", "amount": 10000}
]

# Create a nested dictionary called result that calculates for each department:
# 1. Total sales
# 2. Number of transactions
# 3. Average sales
# Use a for loop and nested dictionaries.

result = {}
for sale in sales:
    dept = sale["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "transactions": 0,
            "average": 0
        }
    result[dept]["total"] += sale["amount"]
    result[dept]["transactions"] += 1
    result[dept]["average"] = result[dept]["total"] / result[dept]["transactions"]
print(result)

# Day 16 - Test 3

products = [
    {"name": "Laptop", "category": "Electronics", "price": 1200},
    {"name": "Mouse", "category": "Electronics", "price": 40},
    {"name": "Desk", "category": "Furniture", "price": 500},
    {"name": "Chair", "category": "Furniture", "price": 300},
    {"name": "Monitor", "category": "Electronics", "price": 800}
]

# Create a list called result that:
# 1. Excludes products from the Furniture category.
# 2. Includes products with a price of at least 100.
# 3. Sorts the products by price in ascending order.
# Use list comprehension and sorted() with lambda.

result = [product for product in products if product["price"] > 100
          and not product["category"] == "Furniture"]
result = sorted(
    result,
    key=lambda x: x["price"]
)
print(result)

# Day 16 - Test 4

employees = [
    {"name": "Alice", "department": "IT", "salary": 80000},
    {"name": "Bob", "department": "HR", "salary": 60000},
    {"name": "Charlie", "department": "IT", "salary": 100000},
    {"name": "David", "department": "HR", "salary": 70000},
    {"name": "Emma", "department": "Sales", "salary": 90000},
    {"name": "Frank", "department": "IT", "salary": 70000}
]

# Create a nested dictionary called result that calculates for each department:
# 1. Total salary
# 2. Number of employees
# 3. Average salary
# Then create a list called top_departments containing the two departments 
# with the highest average salary.
# Use for loops, nested dictionaries, and sorted() with lambda.

result = {}
for employee in employees:
    dept = employee["department"]
    if dept not in result:
        result[dept] = {
            "total": 0,
            "employees": 0,
            "average_salary": 0
        }
    result[dept]["total"] += employee["salary"]
    result[dept]["employees"] += 1
    result[dept]["average_salary"] = result[dept]["total"] / result[dept]["employees"]

top_departments = sorted(
    result,
    key=lambda x: result[x]["average_salary"],
    reverse=True
)[:2]
print(top_departments)

# Day 16 - Test 5

transactions = [
    {"department": "IT", "amount": 5000, "status": "paid"},
    {"department": "HR", "amount": 3000, "status": "unpaid"},
    {"department": "IT", "amount": 7000, "status": "paid"},
    {"department": "Sales", "amount": 6000, "status": "paid"},
    {"department": "HR", "amount": 4000, "status": "paid"},
    {"department": "Sales", "amount": 8000, "status": "unpaid"},
    {"department": "IT", "amount": 9000, "status": "unpaid"}
]

# Part 1
# Create a nested dictionary called result that calculates for each department:
# - Total paid amount
# - Total unpaid amount
# - Number of paid transactions
# Part 2
# Create a list called top_departments containing the two departments with the highest total paid amount.
# Use for loops, nested dictionaries, and sorted() with lambda.

result = {}
for transaction in transactions:
    dept = transaction["department"]
    if dept not in result:
        result[dept] = {
            "paid": 0,
            "unpaid": 0,
            "paid_number": 0
        }
    if transaction["status"] == "paid":
        result[dept]["paid"] += transaction["amount"]
        result[dept]["paid_number"] += 1
    if transaction["status"] == "unpaid":
        result[dept]["unpaid"] += transaction["amount"]

top_departments = sorted(
    result,
    key=lambda dept: result[dept]["paid"],
    reverse=True
)[:2]
print(top_departments)