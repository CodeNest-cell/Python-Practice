# Day 09 - Practice 1

# Create a list called ranking that contains the store names 
# ranked from the highest sales to the lowest sales.
# Print the ranking.

sales = {
    "Sydney": 12500,
    "Melbourne": 9800,
    "Brisbane": 15200,
    "Perth": 7600
}

ranking = sorted(sales, key=sales.get, reverse = True)

print(ranking)

# Day 09 - Practice 2

# You are given the following employee performance scores.
# Create a list called top_3 containing the names of the three employees with the highest scores.
# Print top_3.

employees = {
    "John": 85,
    "Sarah": 92,
    "David": 78,
    "Emma": 96,
    "Michael": 88
}

top_3 = sorted(employees, key=employees.get, reverse=True)[:3]

print(top_3)

# Day 09 - Practice 3

# You are given the following department expenses.
# Create a list called bottom_2 containing the names of the two departments with the lowest expenses.
# Print bottom_2.

expenses = {
    "IT": 4500,
    "HR": 2800,
    "Finance": 6200,
    "Marketing": 3900,
    "Operations": 5100
}

bottom_2 = sorted(expenses, key=expenses.get)[:2]

print(bottom_2)

# Day 09 - Practice 4

# You are given the following sales report.
# Create a list called ranking containing store names ranked by their average transaction value (highest to lowest).
# Average transaction value = total / transactions.

report = {
    "Sydney": {"total": 12000, "transactions": 40},
    "Melbourne": {"total": 18000, "transactions": 60},
    "Brisbane": {"total": 15000, "transactions": 30},
    "Perth": {"total": 9000, "transactions": 45}
}

ranking = sorted(
    report,
    key=lambda store: report[store]["total"] / report[store]["transactions"],
    reverse=True
)

print(ranking)

# Day 09 - Practice 5

# You are given the following employee performance report.
# Create a list called top_it containing the names of the top 2 employees in the IT department, 
# ranked by score (highest to lowest).

employees = {
    "John": {"score": 85, "department": "IT"},
    "Sarah": {"score": 92, "department": "HR"},
    "David": {"score": 78, "department": "IT"},
    "Emma": {"score": 96, "department": "Finance"},
    "Michael": {"score": 88, "department": "IT"},
    "Lisa": {"score": 91, "department": "Finance"}
}

it_employees = []

for employee in employees:
    if employees[employee]["department"] == "IT":
        it_employees.append(employee)

top_it = sorted(
    it_employees, 
    key=lambda employee: employees[employee]["score"],
    reverse=True
)[:2]        

print(top_it)

# Day 09 - Practice 6

# Using the same employees dictionary:
# Create a dictionary called top_scores containing the names and scores of the top 2 employees 
# across all departments.

# Expected structure:
# {
#     "Emma": 96,
#     "Sarah": 92
# }

employees = {
    "John": {"score": 85, "department": "IT"},
    "Sarah": {"score": 92, "department": "HR"},
    "David": {"score": 78, "department": "IT"},
    "Emma": {"score": 96, "department": "Finance"},
    "Michael": {"score": 88, "department": "IT"},
    "Lisa": {"score": 91, "department": "Finance"}
}

top_2 = sorted(
    employees, 
    key=lambda employee: employees[employee]["score"],
    reverse=True)[:2]

print(top_2)

top_scores = {}
for employee in top_2:
    top_scores[employee] = employees[employee]["score"]

print(top_scores)

# Day 09 - Practice 7

# You are given the following department financial report.
# Calculate the expense percentage for each department.
# Then create a dictionary called top_3 containing the three departments 
# with the highest expense percentages.
# Expense percentage = expenses / budget × 100

# Expected structure:
# {
#     "Operations": 95.0,
#     "HR": 90.0,
#     "Finance": 90.0
# }

departments = {
    "IT": {"budget": 50000, "expenses": 42000},
    "HR": {"budget": 30000, "expenses": 27000},
    "Finance": {"budget": 40000, "expenses": 36000},
    "Marketing": {"budget": 25000, "expenses": 20000},
    "Operations": {"budget": 60000, "expenses": 57000}
}

expense_3 = sorted(
    departments,
    key=lambda department: departments[department]["expenses"]/departments[department]["budget"]*100,
    reverse=True
)[:3]

top_3 = {}
for department in expense_3:
    top_3[department] = departments[department]["expenses"]/departments[department]["budget"] * 100

print(top_3)

# Day 09 - Practice 8

# You are given the following sales performance report.

sales = {
    "Sydney": {"revenue": 25000, "target": 20000},
    "Melbourne": {"revenue": 18000, "target": 20000},
    "Brisbane": {"revenue": 30000, "target": 25000},
    "Perth": {"revenue": 22000, "target": 20000},
    "Adelaide": {"revenue": 15000, "target": 18000}
}

# Create a dictionary called top_performers containing the top 2 stores ranked by target 
# achievement percentage.
# Conditions:
# - Only include stores that achieved at least 100% of their target.
# - Rank them from highest to lowest.
# - Store names should be keys and achievement percentages should be values.
# Formula: achievement % = revenue/target * 100

achievement = []

for department in sales:
    percentage = sales[department]["revenue"] / sales[department]["target"] * 100
    if percentage >= 100:
        achievement.append(department)

achievement_sorted = sorted(
    achievement,
    key=lambda department: sales[department]["revenue"] / sales[department]["target"] * 100,
    reverse=True
)[:2]

top_performers = {}

for department in achievement_sorted:
    top_performers[department] = sales[department]["revenue"] / sales[department]["target"] * 100

print(top_performers)

# Day 09 - Practice 9

# You are given the following sales data:

stores = {
    "A": {"revenue": 50000, "cost": 30000, "transactions": 100},
    "B": {"revenue": 40000, "cost": 28000, "transactions": 80},
    "C": {"revenue": 60000, "cost": 42000, "transactions": 120},
    "D": {"revenue": 30000, "cost": 15000, "transactions": 50},
    "E": {"revenue": 45000, "cost": 36000, "transactions": 90}
}

# Create a dictionary called top_3 containing the three stores with the highest profit margin.

# Requirements:
# - Only include stores with revenue of at least 40,000.
# - Rank stores by profit margin (highest to lowest).
# - Store names should be keys and profit margins should be values.

# Formula: profit margin = (revenue-cost)/revenue * 100

departments = []
for department in stores:
    if stores[department]["revenue"] >= 40000:
        departments.append(department)

print(departments)

departments_3 = sorted(
    departments,
    key=lambda department: (stores[department]["revenue"]-stores[department]["cost"])/stores[department]["revenue"] * 100,
    reverse=True
)[:3]

top_3 = {}
for department in departments_3:
    top_3[department] = (stores[department]["revenue"]-stores[department]["cost"])/stores[department]["revenue"] * 100

print(top_3)

# Day 09 - Practice 10

employees = {
    "John": {"department": "IT", "revenue": 80000, "cost": 50000},
    "Sarah": {"department": "HR", "revenue": 60000, "cost": 30000},
    "David": {"department": "IT", "revenue": 90000, "cost": 72000},
    "Emma": {"department": "Finance", "revenue": 100000, "cost": 60000},
    "Michael": {"department": "IT", "revenue": 70000, "cost": 35000},
    "Lisa": {"department": "Finance", "revenue": 50000, "cost": 40000}
}

# Create a dictionary called top_it containing the top 2 IT employees ranked by profit margin.

# Requirements:
# 1. Only include employees in the IT department.
# 2. Calculate each employee's profit margin.
# 3. Rank from highest to lowest.
# 4. Store employee names as keys and profit margins as values.
# Formula: profit margin = (revenue-cost)/revenue * 100

IT_employees = []
for employee in employees:
    if employees[employee]["department"] == "IT":
        IT_employees.append(employee)

print(IT_employees)

IT_employees_sorted = sorted(
    IT_employees,
    key=lambda employee: (employees[employee]["revenue"]-employees[employee]["cost"])/employees[employee]["revenue"] * 100,
    reverse=True
)[:2]

print(IT_employees_sorted)

top_it = {}
for employee in IT_employees_sorted:
    top_it[employee] = (employees[employee]["revenue"]-employees[employee]["cost"])/employees[employee]["revenue"] * 100

print(top_it)

# Day 09 - Test 1

# You are given the following sales data:

sales = {
    "Store A": 12000,
    "Store B": 18000,
    "Store C": 9000,
    "Store D": 15000,
    "Store E": 21000
}

# Create a list called top_3 containing the names of the three stores with the highest sales.
# Print top_3.

top_3 = sorted(
    sales,
    key=sales.get,
    reverse=True
)[:3]

print(top_3)

# Day 09 - Test 2

# You are given the following employee performance data:

employees = {
    "John": {"score": 85, "department": "IT"},
    "Sarah": {"score": 92, "department": "HR"},
    "David": {"score": 78, "department": "IT"},
    "Emma": {"score": 96, "department": "Finance"},
    "Michael": {"score": 88, "department": "IT"}
}

# Create a list called top_it containing the names of the two highest-scoring employees in the 
# IT department.

# Print top_it.

IT_employees = []
for employee in employees:
    if employees[employee]["department"] == "IT":
        IT_employees.append(employee)

top_it = sorted(
    IT_employees,
    key=lambda employee: employees[employee]["score"],
    reverse=True
)[:2]

print(top_it)

# Day 09 - Test 3

# You are given the following department expense data:

departments = {
    "IT": {"budget": 50000, "expenses": 42000},
    "HR": {"budget": 30000, "expenses": 27000},
    "Finance": {"budget": 40000, "expenses": 36000},
    "Marketing": {"budget": 25000, "expenses": 20000},
    "Operations": {"budget": 60000, "expenses": 57000}
}

# Create a dictionary called top_3 containing the three departments with the highest expense percentages.
# Store department names as keys and expense percentages as values.
# Formula: expense percentage = expenses/budget * 100
# Print top_3.

percentage_3 = sorted(
    departments,
    key=lambda department: departments[department]["expenses"]/departments[department]["budget"] * 100,
    reverse=True
)[:3]

top_3 = {}

for department in percentage_3:
    top_3[department] = departments[department]["expenses"]/departments[department]["budget"] * 100

print(top_3)

# Day 09 - Test 4

# You are given the following sales performance data:

stores = {
    "Sydney": {"revenue": 25000, "target": 20000},
    "Melbourne": {"revenue": 18000, "target": 20000},
    "Brisbane": {"revenue": 30000, "target": 25000},
    "Perth": {"revenue": 22000, "target": 20000},
    "Adelaide": {"revenue": 15000, "target": 18000}
}

# Create a dictionary called top_performers containing the top 2 stores by target achievement percentage.
# Requirements:
# - Only include stores with an achievement percentage of at least 100%.
# - Rank from highest to lowest.
# - Store names as keys and achievement percentages as values.
# Formula: achieved percentage = revenue/target * 100
# Print top_performers.

good_store = []
for store in stores:
    percentage = stores[store]["revenue"] / stores[store]["target"] * 100
    if percentage >= 100:
        good_store.append(store)

sorted_store = sorted(
    good_store,
    key=lambda store: stores[store]["revenue"] / stores[store]["target"] * 100,
    reverse=True
)[:2]

top_performers = {}
for store in sorted_store:
    top_performers[store] = stores[store]["revenue"] / stores[store]["target"] * 100

print(top_performers)

# Day 09 - Test 5

# You are given the following employee financial data:

employees = {
    "John": {"revenue": 80000, "cost": 50000},
    "Sarah": {"revenue": 60000, "cost": 30000},
    "David": {"revenue": 90000, "cost": 72000},
    "Emma": {"revenue": 100000, "cost": 60000},
    "Michael": {"revenue": 70000, "cost": 35000}
}

# Create a dictionary called top_2 containing the two employees with the highest profit margins.
# Store employee names as keys and profit margins as values.
# Formula: profit margin = (revenue-cost)/revenue * 100
# Print top_2.

high_2 = sorted(
    employees,
    key=lambda employee: (employees[employee]["revenue"]-employees[employee]["cost"])/employees[employee]["revenue"] * 100,
    reverse=True
)[:2]

top_2 = {}

for employee in high_2:
    top_2[employee] = (employees[employee]["revenue"]-employees[employee]["cost"])/employees[employee]["revenue"] * 100

print(top_2)

# Day 09 - Test 6

# You are given the following sales data:

stores = {
    "A": {"revenue": 50000, "cost": 30000, "transactions": 100},
    "B": {"revenue": 40000, "cost": 28000, "transactions": 80},
    "C": {"revenue": 60000, "cost": 42000, "transactions": 120},
    "D": {"revenue": 30000, "cost": 15000, "transactions": 50},
    "E": {"revenue": 45000, "cost": 36000, "transactions": 90}
}

# Create a dictionary called top_3 containing the three stores with the highest profit margins.

# Requirements:
# - Only include stores with revenue of at least 40,000.
# - Rank from highest to lowest.
# - Store names as keys and profit margins as values.
# Formula: profit margin = (revenue-cost)/revenue * 100
# Print top_3.

high_revenue = []
for store in stores:
    if stores[store]["revenue"] >= 40000:
        high_revenue.append(store)

good_store = sorted(
    high_revenue,
    key=lambda store: (stores[store]["revenue"]-stores[store]["cost"])/stores[store]["revenue"] * 100,
    reverse=True
)[:3]

top_3 = {}
for store in good_store:
    top_3[store] = (stores[store]["revenue"]-stores[store]["cost"])/stores[store]["revenue"] * 100

print(top_3)

# Day 09 - Test 7

# You are given the following employee data:

employees = {
    "John": {"department": "IT", "revenue": 80000, "cost": 50000},
    "Sarah": {"department": "HR", "revenue": 60000, "cost": 30000},
    "David": {"department": "IT", "revenue": 90000, "cost": 72000},
    "Emma": {"department": "Finance", "revenue": 100000, "cost": 60000},
    "Michael": {"department": "IT", "revenue": 70000, "cost": 35000},
    "Lisa": {"department": "Finance", "revenue": 50000, "cost": 40000}
}

# Create a dictionary called top_it containing the top 2 employees in the IT department 
# ranked by profit margin.

# Requirements:
# - Only include employees in the IT department.
# - Rank by profit margin (highest to lowest).
# - Store employee names as keys and profit margins as values.
# Formula: profit margin = (revenue-cost)/revenue * 100
# Print top_it.

IT_employees = []
for employee in employees:
    if employees[employee]["department"] == "IT":
        IT_employees.append(employee)

top_IT = sorted(
    IT_employees,
    key=lambda employee: (employees[employee]["revenue"]-employees[employee]["cost"])/employees[employee]["revenue"] * 100,
    reverse=True
)[:2]

top_it = {}
for employee in top_IT:
    top_it[employee] = (employees[employee]["revenue"]-employees[employee]["cost"])/employees[employee]["revenue"] * 100

print(top_it)

# Day 09 - Test 8

# You are given the following department performance data:

departments = {
    "IT": {"revenue": 100000, "cost": 70000},
    "HR": {"revenue": 50000, "cost": 20000},
    "Finance": {"revenue": 80000, "cost": 40000},
    "Marketing": {"revenue": 60000, "cost": 48000},
    "Operations": {"revenue": 90000, "cost": 45000}
}

# Create a dictionary called top_3 containing the three departments with the highest profit margins.
# Requirements:
# - Only include departments with revenue of at least 60,000.
# - Only include departments with a profit margin of at least 40%
# - Rank from highest to lowest.
# - Store department names as keys and profit margins as values.
# Formula = profit margin = (revenue-cost)/revenue * 100
# Print top_3.

high_revenue_and_profit_margin = []
for department in departments:
    profit_margin = (departments[department]["revenue"]-departments[department]["cost"])/departments[department]["revenue"] * 100
    if departments[department]["revenue"] >= 60000 and profit_margin >= 40:
        high_revenue_and_profit_margin.append(department)

profit_margin = sorted(
    high_revenue_and_profit_margin,
    key=lambda department: (departments[department]["revenue"]-departments[department]["cost"])/departments[department]["revenue"] * 100,
    reverse=True
)[:3]

top_3 = {}
for department in profit_margin:
    top_3[department] = (departments[department]["revenue"]-departments[department]["cost"])/departments[department]["revenue"] * 100

print(top_3)

# Day 09 - Test 9

# You are given the following invoice data:

invoices = [
    {"dept": "IT", "amount": 5000, "paid": False},
    {"dept": "HR", "amount": 3000, "paid": True},
    {"dept": "IT", "amount": 7000, "paid": False},
    {"dept": "Finance", "amount": 8000, "paid": False},
    {"dept": "HR", "amount": 2000, "paid": False},
    {"dept": "Finance", "amount": 4000, "paid": True}
]

# Create a dictionary called top_2 containing the two departments with the highest unpaid invoice totals.
# Requirements:
# - Only include unpaid invoices.
# - Calculate total unpaid amount for each department.
# - Rank departments from highest to lowest.
# - Store department names as keys and unpaid totals as values.
# Print top_2.

departments = {}

for invoice in invoices:
    if invoice["paid"] == False:
        dept = invoice["dept"]
        if dept not in departments:
            departments[dept] = 0
        departments[dept] += invoice["amount"]

print(departments)

two_dept = sorted(
    departments,
    key=departments.get,
    reverse=True
)[:2]

top_2 = {}
for dept in two_dept:
    top_2[dept] = departments[dept]

print(top_2)

# Day 09 - Test 10

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 30000},
    {"name": "Phone", "revenue": 40000, "cost": 28000},
    {"name": "Tablet", "revenue": 30000, "cost": 15000},
    {"name": "Monitor", "revenue": 20000, "cost": 10000},
    {"name": "Keyboard", "revenue": 10000, "cost": 7000}
]

# Create a dictionary top_3 containing the three products with the highest profit margins.
# Requirements:
# - Calculate profit margin: (revenue - cost) / revenue * 100
# - Only include products with revenue of at least 20000.
# - Sort by profit margin, highest to lowest.
# - Store product names as keys and profit margins as values.
# - Print top_3.

high_revenue = []
for product in products:
    if product["revenue"] >= 20000:
        high_revenue.append(product)

print(high_revenue)

three_product = sorted(
    high_revenue,
    key=lambda product: (product["revenue"]-product["cost"])/product["revenue"] * 100,
    reverse=True
)[:3]

top_3 = {}
for product in three_product:
    top_3[product["name"]] = (product["revenue"]-product["cost"])/product["revenue"] * 100

print(top_3)