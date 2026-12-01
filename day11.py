# Function

def calculate_profit(revenue, cost):
    profit = revenue - cost
    return profit

result = calculate_profit(50000, 30000)

print(result)

# Day 11 - Practice 1

# Write a function called calculate_revenue that:
# 1. Takes price and quantity as parameters.
# 2. Calculates total revenue (price × quantity).
# 3. Returns the result.

# Then call the function with:
# - price = 25
# - quantity = 40

# Expected output: 
# 1000

def calculate_revenue(price, quantity):
    revenue = price * quantity
    return revenue

result = calculate_revenue(25, 40)

print(result)

# Day 11 - Practice 2

# Write a function called calculate_profit_margin that:
# 1. Takes revenue and cost as parameters.
# 2. Calculates profit.
# 3. Calculates profit margin as a percentage.
# Formula: profit margin = (revenue-cost)/revenue * 100
# 4. Returns the profit margin.

# Call the function with:
# - revenue = 80,000
# - cost = 52,000

# Expected output:
# 35.0

def calculate_profit_margin(revenue, cost):
    profit_margin = (revenue-cost)/revenue * 100
    return profit_margin

result = calculate_profit_margin(80000, 52000)

print(result)

# Day 11 - Practice 3

def calculate_financials(revenue, cost):
    profit = revenue - cost
    margin = profit / revenue * 100
    return profit, margin

result = calculate_financials(80000, 52000)

print(result)

# Output:
# (28000, 35.0)

profit, margin = calculate_financials(80000, 52000)

print(profit)
print(margin)

# Output:
# 28000
# 35.0

# Write a function called analyze_sales that:
# 1. Takes revenue, cost, and transactions as parameters.
# 2. Calculates total profit.
# 3. Calculates average revenue per transaction.
# 4. Returns both values.
# Call the function with:
# - revenue = 60,000
# - cost = 36,000
# - transactions = 120
# Store the returned values in two separate variables and print them.

# Expected output:
# 24000
# 500.0

def analyze_sales(revenue, cost, transactions):
    total_profit = revenue - cost
    average_revenue = revenue / transactions
    return total_profit, average_revenue

total_profit, average_revenue = analyze_sales(60000, 36000, 120)

print(total_profit)
print(average_revenue)

# Day 11 - Practice 4

stores = [
    {"name": "Sydney", "revenue": 50000, "cost": 32000},
    {"name": "Melbourne", "revenue": 65000, "cost": 40000},
    {"name": "Brisbane", "revenue": 40000, "cost": 25000}
]

# Write a function called analyze_store that:
# 1. Takes one store dictionary as a parameter.
# 2. Calculates its profit.
# 3. Calculates its profit margin (%).
# profit margin (%) = profit/revenue * 100
# 4. Returns both values.
# Then:
# - Loop through stores.
# - Call your function for each store.
# - Print the store name, profit, and profit margin.

# Expected output:
# Sydney 18000 36.0
# Melbourne 25000 38.4615...
# Brisbane 15000 37.5

def analyze_store(store):
    profit = store["revenue"] - store["cost"]
    profit_margin = profit / store["revenue"] * 100
    return profit, profit_margin

for store in stores:
    profit, profit_margin = analyze_store(store)
    print(store["name"], profit, profit_margin)

# Day 11 - Practice 5

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 35000},
    {"name": "Phone", "revenue": 40000, "cost": 22000},
    {"name": "Tablet", "revenue": 30000, "cost": 21000},
    {"name": "Monitor", "revenue": 20000, "cost": 12000}
]

# Write a function called calculate_profit that:
# 1. Takes a product dictionary as a parameter.
# 2. Calculates its profit.
# 3. Returns the profit.
# Then:
# - Sort the products by profit in descending order.
# - Use your function inside sorted() with key=lambda.
# - Print the top 3 products and their profits.

# Expected output:
# Phone 18000
# Laptop 15000
# Monitor 8000

def calculate_profit(product):
    profit = product["revenue"] - product["cost"]
    return profit

top_3 = sorted(
    products,
    key=lambda x: calculate_profit(x),
    reverse=True
)[:3]

for product in top_3:
    print(product["name"], calculate_profit(product))

# Day 11 - Practice 6

# Use the following data:

employees = [
    {"name": "Alex", "salary": 75000, "bonus": 5000},
    {"name": "Sarah", "salary": 85000, "bonus": 3000},
    {"name": "James", "salary": 65000, "bonus": 7000},
    {"name": "Emma", "salary": 90000, "bonus": 2000}
]

# Write a function called calculate_total_compensation that:
# 1. Takes an employee dictionary as a parameter.
# 2. Calculates salary + bonus.
# 3. Returns the total compensation.
# Then:
# - Sort employees by total compensation in descending order.
# - Extract the top 3 employees.
# - Print their names and total compensation.

# Expected output:
# Sarah 88000
# Alex 80000
# Emma 92000

def calculate_total_compensation(employee):
    total_compensation = employee["salary"] + employee["bonus"]
    return total_compensation

top_3 = sorted(
    employees,
    key=lambda x: calculate_total_compensation(x),
    reverse=True
)[:3]

for employee in top_3:
    print(employee["name"], calculate_total_compensation(employee))

# Day 11 - Test 1

# Write a function called calculate_net_income that:
# 1. Takes revenue and expenses as parameters.
# 2. Calculates net income (revenue - expenses).
# 3. Returns the result.
# Call the function with:
# - revenue = 75,000
# - expenses = 48,000
# Print the result.

# Expected output:
# 27000

def calculate_net_income(revenue, expenses):
    net_income = revenue - expenses
    return net_income

result = calculate_net_income(75000, 48000)

print(result)

# Day 11 - Test 2

# Write a function called calculate_expense_ratio that:
# 1. Takes expenses and revenue as parameters.
# 2. Calculates the expense ratio as a percentage.
# 3. Returns the result.
# Formula: Expense Ratio = Expenses/Revenue * 100

# Call the function with:
# - expenses = 24,000
# - revenue = 80,000
# Print the result.

# Expected output:
# 30.0

def calculate_expense_ratio(expenses, revenue):
    expense_ratio = expenses / revenue * 100
    return expense_ratio

result = calculate_expense_ratio(24000, 80000)

print(result)

# Day 11 - Test 3

# Write a function called analyze_employee that:
# 1. Takes an employee dictionary as a parameter.
# 2. Calculates annual salary after bonus (salary + bonus).
# 3. Calculates monthly salary after bonus (annual salary / 12).
# 4. Returns both values.

# Use this data:
employee = {
    "name": "Daniel",
    "salary": 72000,
    "bonus": 6000
}

# Store the returned values in two separate variables and print them.

# Expected output:
# 78000
# 6500.0

def analyze_employee(employee):
    annual_salary = employee["salary"] + employee["bonus"]
    monthly_salary = annual_salary / 12
    return annual_salary, monthly_salary

annual_salary, monthly_salary = analyze_employee(employee)

print(annual_salary)
print(monthly_salary)

# Day 11 - Test 4

# Write a function called calculate_order_total that:
# 1. Takes an order dictionary as a parameter.
# 2. Calculates total order value (price × quantity).
# 3. Returns the result.

# Use this data:
order = {
    "product": "Keyboard",
    "price": 85,
    "quantity": 12
}

# Call the function and print the result.

# Expected output:
# 1020

def calculate_order_total(order):
    total_order_value = order["price"] * order["quantity"]
    return total_order_value

total_order_value = calculate_order_total(order)

print(total_order_value)

# Day 11 - Test 5

# Write a function called calculate_profit that:
# 1. Takes a product dictionary as a parameter.
# 2. Calculates profit (revenue - cost).
# 3. Returns the profit.
# Use this data:

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 32000},
    {"name": "Phone", "revenue": 30000, "cost": 18000},
    {"name": "Tablet", "revenue": 20000, "cost": 15000}
]

# Then:
# - Loop through products.
# - Call your function for each product.
# - Print each product's name and profit.

# Expected output:
# Laptop 18000
# Phone 12000
# Tablet 5000

def calculate_profit(product):
    profit = product["revenue"] - product["cost"]
    return profit

for product in products:
    print(product["name"], calculate_profit(product))

# Day 11 - Test 6

# Write a function called calculate_total_cost that:
# 1. Takes an invoice dictionary as a parameter.
# 2. Calculates total cost (amount + tax).
# 3. Returns the result.

# Use this data:
invoices = [
    {"id": 101, "amount": 500, "tax": 50},
    {"id": 102, "amount": 800, "tax": 80},
    {"id": 103, "amount": 300, "tax": 30}
]

# Then:
# - Loop through invoices.
# - Call your function for each invoice.
# - Print the invoice ID and total cost.

# Expected output:
# 101 550
# 102 880
# 103 330

def calculate_total_cost(invoice):
    total_cost = invoice["amount"] + invoice["tax"]
    return total_cost

for invoice in invoices:
    print(invoice["id"], calculate_total_cost(invoice))

# Day 11 - Test 7

# Write a function called calculate_margin that:
# 1. Takes a product dictionary as a parameter.
# 2. Calculates profit margin as a percentage.
# 3. Returns the result.
# Formula: (revenue-cost)/revenue * 100

# Use this data:
products = [
    {"name": "A", "revenue": 40000, "cost": 28000},
    {"name": "B", "revenue": 60000, "cost": 36000},
    {"name": "C", "revenue": 50000, "cost": 40000}
]

# Then:
# - Loop through products.
# - Call your function for each product.
# - Print the product name and profit margin.

# Expected output:
# A 30.0
# B 40.0
# C 20.0

def calculate_margin(product):
    profit_margin = (product["revenue"]-product["cost"])/product["revenue"] * 100
    return profit_margin

for product in products:
    print(product["name"], calculate_margin(product))

# Day 11 - Test 8

# Write a function called calculate_profit that:
# 1. Takes a product dictionary as a parameter.
# 2. Calculates profit (revenue - cost).
# 3. Returns the profit.

# Use this data:
products = [
    {"name": "Laptop", "revenue": 50000, "cost": 35000},
    {"name": "Phone", "revenue": 40000, "cost": 20000},
    {"name": "Tablet", "revenue": 30000, "cost": 15000},
    {"name": "Monitor", "revenue": 25000, "cost": 10000}
]

# Then:
# - Sort products by profit in descending order.
# - Extract the top 2 products.
# - Print their names and profits.

# Expected output:
# Phone 20000
# Tablet 15000

def calculate_profit(product):
    profit = product["revenue"] - product["cost"]
    return profit

top_2 = sorted(
    products,
    key=lambda x: calculate_profit(x),
    reverse=True
)[:2]

for product in top_2:
    print(product["name"], calculate_profit(product))

# Day 11 - Test 9

# Write a function called classify_performance that:
# 1. Takes an employee dictionary as a parameter.
# 2. Calculates performance score (sales / target × 100).
# 3. Returns:
#    - "Excellent" if score is 120 or higher.
#    - "Good" if score is 100 or higher.
#    - "Needs Improvement" otherwise.

# Use this data:
employees = [
    {"name": "Alex", "sales": 130000, "target": 100000},
    {"name": "Sarah", "sales": 95000, "target": 100000},
    {"name": "James", "sales": 110000, "target": 100000}
]

# Then:
# - Loop through employees.
# - Call your function for each employee.
# - Print their name and performance classification.

# Expected output:
# Alex Excellent
# Sarah Needs Improvement
# James Good

def classify_performance(employee):
    performance_score = employee["sales"] / employee["target"] * 100
    if performance_score >= 120:
        return "Excellent"
    elif performance_score >= 100:
        return "Good"
    else:
        return "Needs Improvement"

for employee in employees:
    print(employee["name"], classify_performance(employee))

# Day 11 - Test 10

# Write a function called analyze_department that:
# 1. Takes a department dictionary as a parameter.
# 2. Calculates total profit (revenue - cost).
# 3. Calculates profit margin as a percentage.
# 4. Returns both values.

# Use this data:
departments = [
    {"name": "IT", "revenue": 80000, "cost": 50000},
    {"name": "HR", "revenue": 40000, "cost": 30000},
    {"name": "Sales", "revenue": 100000, "cost": 60000},
    {"name": "Marketing", "revenue": 60000, "cost": 45000}
]

# Then:
# - Sort departments by total profit in descending order.
# - Extract the top 3 departments.
# - Print department name, total profit, and profit margin.

# Expected output:
# Sales 40000 40.0
# IT 30000 37.5
# HR 10000 25.0

def analyze_department(department):
    total_profit = department["revenue"] - department["cost"]
    profit_margin = total_profit / department["revenue"] * 100
    return total_profit, profit_margin

top_3 = sorted(
    departments,
    key=lambda x: analyze_department(x)[0],
    reverse=True
)[:3]

for department in top_3:
    total_profit, profit_margin = analyze_department(department)
    print(department["name"], total_profit, profit_margin)