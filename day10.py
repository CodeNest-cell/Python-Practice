# Day 10 - Practice 1

# You are given the following sales data.

sales = [
    {"product": "Laptop", "category": "Electronics", "revenue": 50000},
    {"product": "Phone", "category": "Electronics", "revenue": 80000},
    {"product": "Desk", "category": "Furniture", "revenue": 30000},
    {"product": "Chair", "category": "Furniture", "revenue": 45000},
    {"product": "Tablet", "category": "Electronics", "revenue": 60000}
]

# Sort the products using these two criteria:
# 1. Sort by category in alphabetical order.
# 2. Within each category, sort by revenue from highest to lowest.
# Print the sorted list.

sales_sorted = sorted(
    sales,
    key=lambda x: (x["category"], -x["revenue"])
)

print(sales_sorted)

# Day 10 - Practice 2

# You are given employee performance data.

employees = [
    {"name": "John", "dept": "IT", "score": 85, "salary": 80000},
    {"name": "Sarah", "dept": "HR", "score": 92, "salary": 70000},
    {"name": "Michael", "dept": "IT", "score": 92, "salary": 95000},
    {"name": "Emma", "dept": "HR", "score": 85, "salary": 85000},
    {"name": "David", "dept": "IT", "score": 92, "salary": 85000}
]

# 1. Sort by score from highest to lowest.
# 2. If employees have the same score, sort by salary from highest to lowest.
# 3. Display only the top 3 employees.

employees_sorted = sorted(
    employees,
    key=lambda x: (-x["score"], -x["salary"])
)[:3]

print(employees_sorted)

# Day 10 - Practice 3

# You are given the following store performance data.

stores = [
    {"name": "Store A", "profit": 15000, "customers": 300},
    {"name": "Store B", "profit": 20000, "customers": 400},
    {"name": "Store C", "profit": 15000, "customers": 500},
    {"name": "Store D", "profit": 25000, "customers": 200},
    {"name": "Store E", "profit": 20000, "customers": 350}
]

# 1. Sort by profit from highest to lowest.
# 2. If profit is equal, sort by customers from highest to lowest.
# 3. Display the top 3 stores.

stores_sorted = sorted(
    stores,
    key=lambda x: (-x["profit"], -x["customers"])
)[:3]

print(stores_sorted)

# Day 10 - Practice 4

# You are given the following sales transactions.

transactions = [
    {"dept": "IT", "revenue": 50000, "cost": 30000},
    {"dept": "HR", "revenue": 40000, "cost": 20000},
    {"dept": "IT", "revenue": 60000, "cost": 45000},
    {"dept": "Finance", "revenue": 70000, "cost": 35000},
    {"dept": "HR", "revenue": 50000, "cost": 20000},
    {"dept": "Finance", "revenue": 80000, "cost": 60000}
]

# 1. Calculate the profit margin for each transaction.
# Profit Margin = (Revenue-Cost)/Revenue * 100
# 2. Sort transactions by profit margin from highest to lowest.
# 3. Display only the top 3 transactions.

profit_margin = sorted(
    transactions,
    key=lambda x: (x["revenue"]-x["cost"])/x["revenue"] * 100,
    reverse=True
)[:3]

print(profit_margin)

# Day 10 - Practice 5

# You are given the following product data.

products = [
    {"name": "A", "revenue": 50000, "cost": 30000, "units": 100},
    {"name": "B", "revenue": 80000, "cost": 40000, "units": 200},
    {"name": "C", "revenue": 60000, "cost": 30000, "units": 150},
    {"name": "D", "revenue": 90000, "cost": 60000, "units": 300},
    {"name": "E", "revenue": 70000, "cost": 35000, "units": 100}
]

# Calculate profit margin for each product.
# Sort by profit margin from highest to lowest.
# If two products have the same profit margin, sort by revenue from highest to lowest.
# Display the top 3 products.

products_sorted = sorted(
    products,
    key=lambda x: (
        (x["revenue"]-x["cost"])/x["revenue"] * 100,
        x["revenue"]
    ),
    reverse=True
)[:3]

print(products_sorted)

# Day 10 - Practice 6

# You are given the following sales data.

sales = [
    {"product": "A", "revenue": 50000, "cost": 30000},
    {"product": "B", "revenue": 80000, "cost": 40000},
    {"product": "C", "revenue": 15000, "cost": 5000},
    {"product": "D", "revenue": 90000, "cost": 60000},
    {"product": "E", "revenue": 70000, "cost": 35000},
    {"product": "F", "revenue": 25000, "cost": 10000}
]

# 1. Select products with revenue of at least 30,000.
# 2. Sort the selected products by profit (revenue − cost), highest to lowest.
# 3. Display only the top 3 products.

filtered_sales = []
for sale in sales:
    if sale["revenue"] >= 30000:
        filtered_sales.append(sale)

top_3 = sorted(
    filtered_sales,
    key=lambda x: x["revenue"] - x["cost"],
    reverse=True
)[:3]

print(top_3)

# Day 10 - Practice 7

# You are given the following employee data.

employees = [
    {"name": "John", "dept": "IT", "salary": 80000, "performance": 85},
    {"name": "Sarah", "dept": "HR", "salary": 70000, "performance": 95},
    {"name": "Michael", "dept": "IT", "salary": 95000, "performance": 95},
    {"name": "Emma", "dept": "HR", "salary": 85000, "performance": 80},
    {"name": "David", "dept": "IT", "salary": 85000, "performance": 95},
    {"name": "Lisa", "dept": "Finance", "salary": 90000, "performance": 90}
]

# 1. Select employees with performance scores of at least 85.
# 2. Sort by performance from highest to lowest.
# 3. If performance is equal, sort by salary from highest to lowest.
# 4. Display the top 3 employees.

filtered_employees = []
for employee in employees:
    if employee["performance"] >= 85:
        filtered_employees.append(employee)

top_3 = sorted(
    filtered_employees,
    key=lambda x:(-x["performance"], -x["salary"])
)[:3]

print(top_3)

# Day 10 - Practice 8

# You are given the following sales data.

sales = [
    {"dept": "IT", "revenue": 50000},
    {"dept": "HR", "revenue": 30000},
    {"dept": "IT", "revenue": 70000},
    {"dept": "HR", "revenue": 40000},
    {"dept": "Finance", "revenue": 60000},
    {"dept": "Finance", "revenue": 80000},
    {"dept": "IT", "revenue": 30000}
]

# Calculate total revenue for each department.
# Sort departments by total revenue from highest to lowest.
# Display the top 2 departments.

departments_sales = {}

for sale in sales:
    dept = sale["dept"]
    if dept not in departments_sales:
        departments_sales[dept] = 0
    departments_sales[dept] += sale["revenue"]

top_2 = sorted(
    departments_sales,
    key=departments_sales.get,
    reverse=True
)[:2]

print(top_2)

# Day 10 - Practice 9

# You are given the following sales data.

sales = [
    {"dept": "IT", "revenue": 50000, "cost": 30000},
    {"dept": "HR", "revenue": 40000, "cost": 20000},
    {"dept": "IT", "revenue": 60000, "cost": 20000},
    {"dept": "HR", "revenue": 50000, "cost": 30000},
    {"dept": "Finance", "revenue": 70000, "cost": 30000},
    {"dept": "Finance", "revenue": 30000, "cost": 10000},
    {"dept": "IT", "revenue": 40000, "cost": 20000}
]

# Calculate total revenue for each department.
# Calculate total profit for each department.
# Sort departments by total profit from highest to lowest.
# If total profit is equal, sort by total revenue from highest to lowest.
# Display the top 2 departments.

revenue_profit = {}
for sale in sales:
    dept = sale["dept"]
    if dept not in revenue_profit:
        revenue_profit[dept] = {
            "total_rev": 0,
            "total_cost": 0,
            "total_profit": 0
        }
    revenue_profit[dept]["total_rev"] += sale["revenue"]
    revenue_profit[dept]["total_cost"] += sale["cost"]
    revenue_profit[dept]["total_profit"] = (
        revenue_profit[dept]["total_rev"] 
        - revenue_profit[dept]["total_cost"]
    )

top_2 = sorted(
    revenue_profit,
    key=lambda x: (
        revenue_profit[x]["total_profit"], revenue_profit[x]["total_rev"]
    ),
    reverse=True
)[:2]

print(top_2)

# Day 10 - Practice 10

# You are given the following sales data.

sales = [
    {"dept": "IT", "product": "A", "revenue": 50000, "cost": 30000},
    {"dept": "HR", "product": "B", "revenue": 40000, "cost": 20000},
    {"dept": "IT", "product": "C", "revenue": 70000, "cost": 20000},
    {"dept": "HR", "product": "D", "revenue": 50000, "cost": 30000},
    {"dept": "Finance", "product": "E", "revenue": 80000, "cost": 40000},
    {"dept": "Finance", "product": "F", "revenue": 30000, "cost": 10000},
    {"dept": "IT", "product": "G", "revenue": 40000, "cost": 20000},
    {"dept": "Finance", "product": "H", "revenue": 60000, "cost": 20000}
]

# 1. Calculate total revenue and total profit for each department.
# 2. Calculate profit margin for each department.
# Profit Margin = (TotalProfit/TotalRevenue) * 100
# 3. Exclude departments with total revenue below 100,000.
# 4. Sort by profit margin from highest to lowest.
# 5. If profit margins are equal, sort by total revenue from highest to lowest.
# 6. Display the top 2 departments.

rev_profit = {}
for sale in sales:
    dept = sale["dept"]
    if dept not in rev_profit:
        rev_profit[dept] = {
            "total_rev": 0,
            "total_cost": 0,
            "total_profit": 0,
            "profit_margin": 0
        }
    rev_profit[dept]["total_rev"] += sale["revenue"]
    rev_profit[dept]["total_cost"] += sale["cost"]
    rev_profit[dept]["total_profit"] = (
        rev_profit[dept]["total_rev"]
        - rev_profit[dept]["total_cost"]
    )
    rev_profit[dept]["profit_margin"] = (
        rev_profit[dept]["total_profit"]/rev_profit[dept]["total_rev"] * 100
    )

high_rev = []
for dept in rev_profit:
    if rev_profit[dept]["total_rev"] >= 100000:
        high_rev.append(dept)

top_2 = sorted(
    high_rev,
    key=lambda x: (
        rev_profit[x]["profit_margin"], 
        rev_profit[x]["total_rev"]
    ),
    reverse=True
)[:2]

# Day 10 - Test 1

# You are given the following product data.

products = [
    {"name": "A", "category": "Electronics", "revenue": 50000, "cost": 30000},
    {"name": "B", "category": "Furniture", "revenue": 40000, "cost": 15000},
    {"name": "C", "category": "Electronics", "revenue": 80000, "cost": 50000},
    {"name": "D", "category": "Furniture", "revenue": 60000, "cost": 20000},
    {"name": "E", "category": "Electronics", "revenue": 30000, "cost": 10000}
]

# 1. Select products with revenue of at least 40,000.
# 2. Calculate profit for each product (revenue − cost).
# 3. Sort by profit from highest to lowest.
# 4. Display the top 3 products.

high_rev = []

for product in products:
    if product["revenue"] >= 40000:
        high_rev.append(product)

profit = {}

for product in high_rev:
    name = product["name"]
    if name not in profit:
        profit[name] = product["revenue"] - product["cost"]

top_3 = sorted(
    profit,
    key=profit.get,
    reverse=True
)[:3]

print(top_3)

# Day 10 - Test 2

# You are given the following employee data.

employees = [
    {"name": "John", "dept": "IT", "salary": 80000},
    {"name": "Sarah", "dept": "HR", "salary": 70000},
    {"name": "Michael", "dept": "IT", "salary": 95000},
    {"name": "Emma", "dept": "HR", "salary": 85000},
    {"name": "David", "dept": "IT", "salary": 75000},
    {"name": "Lisa", "dept": "Finance", "salary": 90000}
]

# 1. Calculate the total salary for each department.
# 2. Calculate the number of employees in each department.
# 3. Calculate the average salary for each department.
# 4. Display departments with an average salary of at least 80,000.

departments = {}

for employee in employees:
    dept = employee["dept"]
    if dept not in departments:
        departments[dept] = {
            "salary": 0,
            "count": 0,
            "average_salary": 0
        }
    departments[dept]["salary"] += employee["salary"]
    departments[dept]["count"] += 1
    departments[dept]["average_salary"] = departments[dept]["salary"] / departments[dept]["count"]

print(departments)

average_salary = []
for department in departments:
    if departments[department]["average_salary"] >= 80000:
        average_salary.append(department)

print(average_salary)

# Day 10 - Test 3

# You are given the following invoice data.

invoices = [
    {"dept": "IT", "amount": 5000, "paid": False},
    {"dept": "HR", "amount": 3000, "paid": True},
    {"dept": "IT", "amount": 7000, "paid": False},
    {"dept": "HR", "amount": 4000, "paid": False},
    {"dept": "Finance", "amount": 6000, "paid": False},
    {"dept": "Finance", "amount": 2000, "paid": True},
    {"dept": "IT", "amount": 3000, "paid": True}
]

# 1. Calculate the total unpaid invoice amount for each department.
# 2. Count the number of unpaid invoices for each department.
# 3. Calculate the average unpaid invoice amount for each department.
# 4. Display departments with an average unpaid invoice amount of at least 4,000.

unpaid = {}
# {
# 'IT': {'total_unpaid': 12000, 'count': 2, 'average_unpaid': 6000.0}, 
# 'HR': {'total_unpaid': 4000, 'count': 1, 'average_unpaid': 4000.0}, 
# 'Finance': {'total_unpaid': 6000, 'count': 1, 'average_unpaid': 6000.0}
# }

for invoice in invoices:
    if invoice["paid"] == False:
        dept = invoice["dept"]
        if dept not in unpaid:
            unpaid[dept] = {
                "total_unpaid": 0,
                "count": 0,
                "average_unpaid": 0
            }
        unpaid[dept]["total_unpaid"] += invoice["amount"]
        unpaid[dept]["count"] += 1
        unpaid[dept]["average_unpaid"] = unpaid[dept]["total_unpaid"] / unpaid[dept]["count"]

high_unpaid = []
for dept in unpaid:
    if unpaid[dept]["average_unpaid"] >= 4000:
        high_unpaid.append(dept)

print(high_unpaid)

# Day 10 - Test 4

stores = [
    {"name": "A", "revenue": 80000, "cost": 50000},
    {"name": "B", "revenue": 60000, "cost": 30000},
    {"name": "C", "revenue": 90000, "cost": 40000},
    {"name": "D", "revenue": 70000, "cost": 30000},
    {"name": "E", "revenue": 50000, "cost": 20000}
]

# Calculate profit margin for each store.
# profit margin = (rev-cost)/rev * 100
# Select stores with revenue of at least 60,000.
# Sort by profit margin from highest to lowest.
# If profit margins are equal, sort by revenue from highest to lowest.
# Display the top 3 stores.

profit_margin = {}

for store in stores:
    dept = store["name"]
    if dept not in profit_margin:
        profit_margin[dept] = {
            "profit_margin": (store["revenue"]-store["cost"])/store["revenue"] * 100,
            "revenue": store["revenue"]
        }

high_rev = [] 
for store in profit_margin:
    if profit_margin[store]["revenue"] >= 60000:
        high_rev.append(store)
print(high_rev)

top_3 = sorted(
    high_rev,
    key=lambda x: (
        profit_margin[x]["profit_margin"],
        profit_margin[x]["revenue"]
    ),
    reverse=True
)[:3]

print(top_3)

# Day 10 - Test 5

transactions = [
    {"dept": "IT", "type": "income", "amount": 12000},
    {"dept": "HR", "type": "expense", "amount": 3000},
    {"dept": "IT", "type": "expense", "amount": 5000},
    {"dept": "Finance", "type": "income", "amount": 15000},
    {"dept": "HR", "type": "income", "amount": 8000},
    {"dept": "IT", "type": "income", "amount": 6000},
    {"dept": "Finance", "type": "expense", "amount": 4000}
]

# 1. Calculate total income and total expense for each department.
# 2. Calculate the net profit for each department (income - expense).
# 3. Sort departments by net profit in descending order.
# 4. Display the top 2 departments.

departments = {}

for transaction in transactions:
    dept = transaction["dept"]
    if dept not in departments:
        departments[dept] = {
            "income": 0,
            "expense": 0,
            "profit": 0
        }
    if transaction["type"] == "income":
        departments[dept]["income"] += transaction["amount"]
    if transaction["type"] == "expense":
        departments[dept]["expense"] += transaction["amount"]
    departments[dept]["profit"] = departments[dept]["income"] - departments[dept]["expense"]

top_2 = sorted(
    departments,
    key=lambda x: departments[x]["profit"],
    reverse=True
)[:2]

print(top_2)

# Day 10 - Test 6

products = [
    {"name": "A", "category": "Electronics", "revenue": 50000, "cost": 30000},
    {"name": "B", "category": "Furniture", "revenue": 40000, "cost": 25000},
    {"name": "C", "category": "Electronics", "revenue": 80000, "cost": 50000},
    {"name": "D", "category": "Furniture", "revenue": 60000, "cost": 30000},
    {"name": "E", "category": "Electronics", "revenue": 30000, "cost": 10000},
    {"name": "F", "category": "Furniture", "revenue": 70000, "cost": 40000}
]

# Calculate total revenue and total profit for each category.
# Calculate the profit margin for each category.
# Sort categories by profit margin in descending order.
# Display all categories with a profit margin of at least 40%.
# Formula: profit margin = total profit / total revenue * 100

categories = {}
for product in products:
    category = product["category"]
    if category not in categories:
        categories[category] = {
            "revenue": 0,
            "cost": 0,
            "profit": 0,
            "margin": 0
        }
    categories[category]["revenue"] += product["revenue"]
    categories[category]["cost"] += product["cost"]
    categories[category]["profit"] = categories[category]["revenue"] - categories[category]["cost"]
    categories[category]["margin"] = categories[category]["profit"]/categories[category]["revenue"] * 100

high_margin = {}
for category in categories:
    if categories[category]["margin"] >= 40:
        category = category
        if category not in high_margin:
            high_margin[category] = categories[category]["margin"]


categories_sorted = sorted(
    high_margin,
    key=high_margin.get,
    reverse=True
)

print(categories_sorted)

# Day 10 - Test 7

employees = [
    {"name": "John", "dept": "IT", "salary": 80000},
    {"name": "Sarah", "dept": "HR", "salary": 70000},
    {"name": "Michael", "dept": "IT", "salary": 95000},
    {"name": "Emma", "dept": "HR", "salary": 85000},
    {"name": "David", "dept": "IT", "salary": 75000},
    {"name": "Lisa", "dept": "Finance", "salary": 90000},
    {"name": "James", "dept": "Finance", "salary": 100000}
]

# Calculate the average salary for each department.
# Select departments with an average salary of at least 85,000.
# Sort the selected departments by average salary in descending order.
# Display the top 2 departments.

departments = {}
for employee in employees:
    dept = employee["dept"]
    if dept not in departments:
        departments[dept] = {
            "salary": 0,
            "count": 0,
            "average_salary": 0
        }
    departments[dept]["salary"] += employee["salary"]
    departments[dept]["count"] += 1
    departments[dept]["average_salary"] = departments[dept]["salary"] / departments[dept]["count"]

high_salary = {}
for department in departments:
    if departments[department]["average_salary"] >= 85000:
        high_salary[department] = departments[department]["average_salary"]

top_2 = sorted(
    high_salary,
    key=high_salary.get,
    reverse=True
)[:2]

print(top_2)

# Day 10 - Test 8

sales = [
    {"store": "A", "revenue": 50000},
    {"store": "B", "revenue": 80000},
    {"store": "A", "revenue": 30000},
    {"store": "C", "revenue": 90000},
    {"store": "B", "revenue": 20000},
    {"store": "C", "revenue": 40000},
    {"store": "A", "revenue": 20000}
]

# 1. Calculate total revenue for each store.
# 2. Calculate each store's percentage contribution to total revenue.
# 3. Sort stores by total revenue in descending order.
# 4. Display the top 2 stores and their percentage contributions.

stores = {}
# {'A': 100000, 'B': 100000, 'C': 130000}
for sale in sales:
    store = sale["store"]
    total_rev = 0
    if store not in stores:
        stores[store] = 0
    stores[store] += sale["revenue"]

total_rev = 0
# 330000
for store in stores:
    total_rev += stores[store]

contribution = {}
# {'A': {'rev': 100000, 'contribution': 30.303030303030305}, 'B': {'rev': 100000, 'contribution': 30.303030303030305}, 'C': {'rev': 130000, 'contribution': 39.39393939393939}}
for sale in sales:
    store = sale["store"]
    if store not in contribution:
        contribution[store] = {
            "rev": 0,
            "contribution": 0
        }
    contribution[store]["rev"] += sale["revenue"]
    contribution[store]["contribution"] = contribution[store]["rev"] / total_rev * 100

top_2 = sorted(
    contribution,
    key=lambda x: contribution[x]["rev"],
    reverse=True
)[:2]

result = {}
for store in top_2:
    result[store] = contribution[store]["contribution"]
print(result)

# Day 10 - Test 9

departments = [
    {"dept": "IT", "revenue": 100000, "cost": 60000},
    {"dept": "HR", "revenue": 50000, "cost": 30000},
    {"dept": "IT", "revenue": 80000, "cost": 40000},
    {"dept": "Finance", "revenue": 120000, "cost": 70000},
    {"dept": "HR", "revenue": 70000, "cost": 50000},
    {"dept": "Finance", "revenue": 60000, "cost": 30000}
]

# 1. Calculate total revenue and total cost for each department.
# 2. Calculate total profit for each department.
# 3. Calculate profit margin for each department.
# profit margin = profit/rev * 100
# 4. Sort departments by profit margin in descending order.
# 5. Display all departments with a profit margin of at least 35%.

result = {}
# {'IT': {'rev': 180000, 'cost': 100000, 'profit': 80000, 'margin': 44.44444444444444}, 'HR': {'rev': 120000, 'cost': 80000, 'profit': 40000, 'margin': 33.33333333333333}, 'Finance': {'rev': 180000, 'cost': 100000, 'profit': 80000, 'margin': 44.44444444444444}}
for department in departments:
    dept = department["dept"]
    if dept not in result:
        result[dept] = {
            "rev": 0,
            "cost": 0,
            "profit": 0,
            "margin": 0
        }
    result[dept]["rev"] += department["revenue"]
    result[dept]["cost"] += department["cost"]
    result[dept]["profit"] = result[dept]["rev"] - result[dept]["cost"]
    result[dept]["margin"] = result[dept]["profit"]/result[dept]["rev"] * 100

high_margin = {}
for department in result:
    if result[department]["margin"] >= 35:
        dept = department
        if dept not in high_margin:
            high_margin[dept] = result[department]["margin"]

sorted_departments = sorted(
    high_margin,
    key=high_margin.get,
    reverse=True
)

print(sorted_departments)

# Day 10 - Test 10

stores = [
    {"name": "A", "revenue": 100000, "cost": 60000, "transactions": 200},
    {"name": "B", "revenue": 80000, "cost": 40000, "transactions": 100},
    {"name": "C", "revenue": 120000, "cost": 90000, "transactions": 300},
    {"name": "D", "revenue": 90000, "cost": 45000, "transactions": 150},
    {"name": "E", "revenue": 70000, "cost": 35000, "transactions": 100}
]

# Calculate profit for each store.
# Calculate average transaction value (revenue / transactions).
# Select stores with profit of at least 35,000.
# Sort by average transaction value in descending order.
# If average transaction values are equal, sort by profit in descending order.
# Display the top 3 stores.

result = {}
for store in stores:
    dept = store["name"]
    if dept not in result:
        result[dept] = {
            "profit": 0,
            "average_transaction": 0
        }
    result[dept]["profit"] = store["revenue"] - store["cost"]
    result[dept]["average_transaction"] = store["revenue"] / store["transactions"]

high_profit = []
for dept in result:
    if result[dept]["profit"] >= 35000:
        high_profit.append(dept)

top_3 = sorted(
    high_profit,
    key=lambda x: (
        result[x]["average_transaction"],
        result[x]["profit"]
    ),
    reverse=True
)[:3]
print(top_3)
