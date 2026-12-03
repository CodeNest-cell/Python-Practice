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

# Day 12 - Test 2

sales = [
    {"store": "Sydney", "amount": 12000},
    {"store": "Melbourne", "amount": 15000},
    {"store": "Canberra", "amount": 8000},
    {"store": "Brisbane", "amount": 10000}
]

# Create a function called calculate_total_sales() that:
# 1. Accepts a list of sales dictionaries.
# 2. Calculates the total sales amount.
# 3. Returns the total.

# Expected output:
# 45000

def calculate_total_sales(sale):
    total_sales = 0
    for sale in sales:
        total_sales += sale["amount"]
    return total_sales

print(calculate_total_sales(sales))

# Day 12 - Test 3

# Create a function called analyze_employee() that:
# 1. Accepts one employee dictionary.
# 2. Calculates salary + bonus.
# 3. Returns a dictionary containing "total_pay" and "bonus_percentage".

employee = {
    "name": "John",
    "salary": 60000,
    "bonus": 6000
}

# Expected output:
# {
#     "total_pay": 66000,
#     "bonus_percentage": 9.09
# }

def analyze_employee(employee):
    total_pay = employee["salary"] + employee["bonus"]
    bonus_percentage = employee["bonus"] / total_pay * 100
    result = {
        "total_pay": total_pay,
        "bonus_percentage": round(bonus_percentage, 2)
    }
    return result

print(analyze_employee(employee))

# Day 12 - Test 4

# Create a function called calculate_average() that:
# 1. Accepts a list of student dictionaries.
# 2. Calculates the average score.
# 3. Returns the average.

students = [
    {"name": "John", "score": 80},
    {"name": "Sarah", "score": 90},
    {"name": "Mike", "score": 70},
    {"name": "Emma", "score": 100}
]

# Expected output:
# 85.0

def calculate_average(student):
    total = 0
    count = 0
    for student in students:
        total += student["score"]
        count += 1
    average = total / count
    return average

print(calculate_average(students))

# Day 12 - Test 5

# Create a function called filter_high_performers() that:
# 1. Accepts a list of employee dictionaries.
# 2. Finds employees whose salary is greater than or equal to 70000.
# 3. Stores their dictionaries in a new list.
# 4. Returns the new list.

employees = [
    {"name": "John", "salary": 60000},
    {"name": "Sarah", "salary": 75000},
    {"name": "Mike", "salary": 80000},
    {"name": "Emma", "salary": 65000}
]

# Expected output:
# [{'name': 'Sarah', 'salary': 75000},
#  {'name': 'Mike', 'salary': 80000}]

def filter_high_performers(employee):
    result = []
    for employee in employees:
        if employee["salary"] >= 70000:
            result.append(employee)
    return result

print(filter_high_performers(employees))

# Day 12 - Test 6

# Create a function called calculate_profit() that:
# 1. Accepts one product dictionary.
# 2. Returns revenue minus cost.
# Then:
# 3. Sort products by profit in descending order.
# 4. Print the top 2 products and their profits.

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 30000},
    {"name": "Phone", "revenue": 80000, "cost": 50000},
    {"name": "Tablet", "revenue": 30000, "cost": 10000},
    {"name": "Monitor", "revenue": 40000, "cost": 15000}
]

# Expected output:
# Monitor 25000
# Phone 30000

def calculate_profit(product):
    return product["revenue"] - product["cost"]

result = sorted(
    products,
    key=lambda product: calculate_profit(product),
    reverse=True
)[:2]

for product in result:
    print(product["name"], calculate_profit(product))

# Day 12 - Test 7

# Create a function called calculate_department_totals() that:
# 1. Accepts a list of sales dictionaries.
# 2. Groups sales amounts by department.
# 3. Returns a dictionary containing each department's total sales.

sales = [
    {"department": "IT", "amount": 10000},
    {"department": "HR", "amount": 8000},
    {"department": "IT", "amount": 15000},
    {"department": "Sales", "amount": 12000},
    {"department": "HR", "amount": 7000}
]

# Expected output:
# {
#     "IT": 25000,
#     "HR": 15000,
#     "Sales": 12000
# }

def calculate_department_totals(sale):
    departments = {}
    for sale in sales:
        dept = sale["department"]
        if dept not in departments:
            departments[dept] = 0
        departments[dept] += sale["amount"]
    return departments

print(calculate_department_totals(sales))

# Day 12 - Test 8

# Create a function called analyze_products() that:
# 1. Accepts a list of product dictionaries.
# 2. Calculates each product's profit.
# 3. Stores each product's profit in a new dictionary using the product name as the key.
# 4. Returns the dictionary.

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 30000},
    {"name": "Phone", "revenue": 80000, "cost": 50000},
    {"name": "Tablet", "revenue": 30000, "cost": 10000}
]

# Expected output:
# {
#     "Laptop": 20000,
#     "Phone": 30000,
#     "Tablet": 20000
# }

def analyze_products(product):
    result = {}
    for product in products:
        name = product["name"]
        profit = product["revenue"] - product["cost"]
        result[name] = profit
    return result

print(analyze_products(products))

# Day 12 - Test 9

# Create a function called find_high_average_departments() that:
# 1. Accepts a list of employee dictionaries.
# 2. Calculates the average salary for each department.
# 3. Finds departments with an average salary greater than or equal to 70000.
# 4. Returns a dictionary containing those departments and their average salaries.

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "IT", "salary": 70000},
    {"name": "Mike", "department": "HR", "salary": 50000},
    {"name": "Emma", "department": "HR", "salary": 60000},
    {"name": "David", "department": "Sales", "salary": 90000}
]

# Expected output:
# {
#     "IT": 75000,
#     "Sales": 90000
# }

def find_high_average_departments(employees):
    departments = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in departments:
            departments[dept] = {
                "salary": 0,
                "count": 0,
                "average": 0
            }
        departments[dept]["salary"] += employee["salary"]
        departments[dept]["count"] += 1
    result = {}
    for department in departments:
        average = departments[department]["salary"] / departments[department]["count"]
        if average >= 70000:
            result[department] = average
    return result

print(find_high_average_departments(employees))

# Day 12 - Test 10

# Create a function called analyze_stores() that:
# 1. Accepts a list of store dictionaries.
# 2. Calculates each store's profit.
# 3. Calculates each store's profit margin.
# 4. Returns a dictionary containing each store's profit and profit margin.
# 5. Then use sorted() and lambda to print the top 2 stores by profit.

stores = [
    {"name": "Sydney", "revenue": 80000, "cost": 50000},
    {"name": "Melbourne", "revenue": 60000, "cost": 30000},
    {"name": "Canberra", "revenue": 50000, "cost": 20000},
    {"name": "Brisbane", "revenue": 90000, "cost": 65000}
]

# result = 
# {'Sydney': {'profit': 30000, 'profit_margin': 37.5}, 
# 'Melbourne': {'profit': 30000, 'profit_margin': 50.0}, 
# 'Canberra': {'profit': 30000, 'profit_margin': 60.0}, 
# 'Brisbane': {'profit': 25000, 'profit_margin': 27.77777777777778}}

# Expected output:
# Sydney Profit 30000 Margin 37.5
# Melbourne Profit 30000 Margin 50.0

def analyze_stores(stores):
    result = {}

    for store in stores:
        name = store["name"]

        result[name] = {
            "profit": store["revenue"] - store["cost"],
            "profit_margin": (store["revenue"] - store["cost"]) / store["revenue"] * 100
        }

    return result

result = analyze_stores(stores)

top_2 = sorted(
    result,
    key=lambda store: result[store]["profit"],
    reverse=True
)[:2]

for store in top_2:
    print(
        store,
        "Profit", result[store]["profit"],
        "Margin", result[store]["profit_margin"]
    )