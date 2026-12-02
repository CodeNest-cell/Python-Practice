# Day 12 - Advanced Functions

# Day 12 - Practice 1

employees = [
    {"name": "John", "salary": 60000, "bonus": 5000},
    {"name": "Sarah", "salary": 75000, "bonus": 8000},
    {"name": "Mike", "salary": 50000, "bonus": 3000}
]

# Create a function called calculate_total_pay() that:
# 1. Accepts one employee dictionary.
# 2. Calculates salary + bonus.
# 3. Returns the total pay.
# Then call the function for Sarah and print the result.

# Expected output:
# 83000

def calculate_total_pay(employee):
    total_pay = employee["salary"] + employee["bonus"]
    return total_pay

result = calculate_total_pay(employees[1])

print(result)

# Day 12 - Practice 2

departments = [
    {"name": "IT", "revenue": 50000, "cost": 30000},
    {"name": "HR", "revenue": 40000, "cost": 25000},
    {"name": "Sales", "revenue": 70000, "cost": 45000}
]

# Create a function called calculate_department_profit() that:
# 1. Accepts a list of department dictionaries.
# 2. Calculates the total profit of all departments.
# 3. Returns the total profit.

# Expected output:
# 60000

def calculate_department_profit(department):
    profit = department["revenue"] - department["cost"]
    return profit

total_profit = 0 

for department in departments:
    total_profit += calculate_department_profit(department)

print(total_profit)

# Day 12 - Practice 3

departments = [
    {"name": "IT", "revenue": 50000, "cost": 30000},
    {"name": "HR", "revenue": 40000, "cost": 25000},
    {"name": "Sales", "revenue": 70000, "cost": 45000}
]

# Create a function called analyze_departments() that:
# 1. Accepts a list of department dictionaries.
# 2. Calculates the profit of each department.
# 3. Stores each department's profit in a new dictionary.
# 4. Returns the new dictionary.

# Expected output:
# {
#     "IT": 20000,
#     "HR": 15000,
#     "Sales": 25000
# }

def analyze_departments(departments):
    result = {}

    for department in departments:
        dept = department["name"]
        profit = department["revenue"] - department["cost"]

        result[dept] = profit

    return result


profit = analyze_departments(departments)

print(profit)

# Day 12 - Practice 4

employee = {
    "name": "Sarah",
    "salary": 75000,
    "bonus": 8000
}

# Create a function called analyze_employee() that:
# 1. Accepts one employee dictionary.
# 2. Calculates annual salary including bonus.
# 3. Calculates bonus percentage of total pay.
# 4. Returns both results in a dictionary.

# Expected output:
# {
#     "total_pay": 83000,
#    "bonus_percentage": 9.64
# }

def analyze_employee(employee):
    total_pay = employee["salary"] + employee["bonus"]
    bonus_percentage = employee["bonus"] / total_pay * 100

    result = {
        "total_pay": total_pay,
        "bonus_percentage": round(bonus_percentage, 2)
    }

    return result

result = analyze_employee(employee)
print(result)

# Day 12 - Practice 5

departments = [
    {"name": "IT", "revenue": 50000, "cost": 30000},
    {"name": "HR", "revenue": 40000, "cost": 25000},
    {"name": "Sales", "revenue": 70000, "cost": 45000},
    {"name": "Marketing", "revenue": 60000, "cost": 20000}
]

def calculate_profit(department):
    return department["revenue"] - department["cost"]

top_departments = sorted(
    departments,
    key=lambda department: calculate_profit(department),
    reverse=True
)

top_2 = top_departments[:2]

for department in top_2:
    print(department["name"], calculate_profit(department))

# Expected output:
# Marketing 40000
# IT 20000

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 30000},
    {"name": "Phone", "revenue": 80000, "cost": 50000},
    {"name": "Tablet", "revenue": 30000, "cost": 10000},
    {"name": "Monitor", "revenue": 40000, "cost": 15000}
]

# Create a function called calculate_profit() that accepts one product dictionary.
# Calculate and return its profit.
# Use sorted() and lambda to sort products by profit in descending order.
# Print the top 3 products and their profits.

# Expected output:
# Phone 30000
# Monitor 25000
# Laptop 20000

def calculate_profit(product):
    return product["revenue"] - product["cost"]

top_3 = sorted(
    products,
    key=lambda product: calculate_profit(product),
    reverse=True
)[:3]

for product in top_3:
    print(product["name"], calculate_profit(product))

# Day 12 - Test 1

# Create a function called calculate_profit() that:
# 1. Accepts one product dictionary.
# 2. Calculates revenue minus cost.
# 3. Returns the profit.
# Then call the function for the second product and print the result.

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 30000},
    {"name": "Phone", "revenue": 80000, "cost": 50000},
    {"name": "Tablet", "revenue": 30000, "cost": 10000}
]

# Expected output:
# 30000

def calculate_profit(product):
    profit = product["revenue"] - product["cost"]
    return profit

print(calculate_profit(products[1]))