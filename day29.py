# Day 29 - Advanced Data Analysis

# Day 29 - Practice 1

departments = {
    "IT": {"total_sales": 95000, "employees": 5},
    "HR": {"total_sales": 70000, "employees": 4},
    "Finance": {"total_sales": 95000, "employees": 3},
    "Marketing": {"total_sales": 80000, "employees": 5},
    "Operations": {"total_sales": 70000, "employees": 2}
}

# Sort departments by total_sales (highest first).
# If total_sales is equal, sort by employees (highest first).
# Print the sorted department names.

# Expected output:
# ['IT', 'Finance', 'Marketing', 'HR', 'Operations']

sorted_departments = sorted(
    departments,
    key=lambda x: (-departments[x]["total_sales"], -departments[x]["employees"])
)

print(sorted_departments)

# Day 29 - Practice 2

departments = {
    "IT": {"total_sales": 120000, "employees": 6},
    "HR": {"total_sales": 60000, "employees": 4},
    "Finance": {"total_sales": 90000, "employees": 3},
    "Marketing": {"total_sales": 100000, "employees": 5},
    "Operations": {"total_sales": 80000, "employees": 4}
}

# Calculate the average sales per employee for each department.
# Sort departments by average sales per employee (highest first).
# Print the sorted department names.

# Expected output:
# ['Finance', 'IT', 'Marketing', 'Operations', 'HR']

average_sales = {}
for dept, data in departments.items():
    average_sales[dept] = data["total_sales"] / data["employees"]

sorted_departments = sorted(
    average_sales,
    key=average_sales.get,
    reverse=True
)

print(sorted_departments)


# Day 29 - Practice 3

departments = {
    "IT": {"revenue": 150000, "cost": 90000},
    "HR": {"revenue": 80000, "cost": 60000},
    "Finance": {"revenue": 130000, "cost": 70000},
    "Marketing": {"revenue": 120000, "cost": 85000},
    "Operations": {"revenue": 100000, "cost": 65000}
}

# Calculate the profit for each department.
# Calculate the profit margin (%) for each department.
# Find the top 3 departments based on profit margin.
# Print their department names and profit margins.

# Expected output:
# Finance: 46.15%
# IT: 40.00%
# Operations: 35.00%

result = {}
for dept, data in departments.items():
    result[dept] = {
        "profit": data["revenue"] - data["cost"],
        "profit_margin": (data["revenue"] - data["cost"]) / data["revenue"] * 100
    }
profit_margin = {}
for dept in result:
    profit_margin[dept] = result[dept]["profit_margin"]
top_3 = sorted(
    profit_margin,
    key=profit_margin.get,
    reverse=True
)[:3]
for dept in top_3:
    print(dept, profit_margin[dept])

# Day 29 - Test Q1

sales = {
    "Alice": {"revenue": 12000, "orders": 30},
    "Bob": {"revenue": 15000, "orders": 25},
    "Charlie": {"revenue": 12000, "orders": 20},
    "David": {"revenue": 18000, "orders": 40},
    "Emma": {"revenue": 15000, "orders": 35}
}

# Calculate the average revenue per order for each employee.
# Sort employees by average revenue per order (highest first).
# If two employees have the same average, sort by name alphabetically.
# Print the top 3 employee names.

# Expected output:
# ['Bob', 'Charlie', 'David']

average_revenue = {}
for x, data in sales.items():
    average_revenue[x] = data["revenue"] / data["orders"]
ordered = sorted(
    average_revenue,
    key=lambda x: (-average_revenue[x], x)
)[:3]
print(ordered)

# Day 29 - Test Q2

transactions = [
    {"department": "IT", "amount": 5000, "status": "approved"},
    {"department": "HR", "amount": 3000, "status": "approved"},
    {"department": "IT", "amount": 4000, "status": "rejected"},
    {"department": "Finance", "amount": 7000, "status": "approved"},
    {"department": "HR", "amount": 2000, "status": "rejected"},
    {"department": "Finance", "amount": 5000, "status": "approved"},
    {"department": "IT", "amount": 6000, "status": "approved"}
]

# Calculate the total approved amount for each department.
# Sort departments by total approved amount (highest first).
# Print the top 2 department names.

# Expected output:
# ['IT', 'Finance']

departments = {}
for x in transactions:
    dept = x["department"]
    if dept not in departments:
        departments[dept] = 0
    if x["status"] == "approved":
        departments[dept] += x["amount"]
top_2 = sorted(departments, key=departments.get, reverse=True)[:2]
print(top_2)

# Day 29 - Test Q3

employees = [
    {"name": "Alice", "department": "IT", "salary": 80000},
    {"name": "Bob", "department": "HR", "salary": 60000},
    {"name": "Charlie", "department": "IT", "salary": 90000},
    {"name": "David", "department": "HR", "salary": 70000},
    {"name": "Emma", "department": "Finance", "salary": 85000},
    {"name": "Frank", "department": "Finance", "salary": 75000},
    {"name": "Grace", "department": "IT", "salary": 70000}
]

# Calculate the average salary for each department.
# Find the department with the highest average salary.
# Print the department name and its average salary.

# Expected output:
# IT: 80000

departments = {}
for x in employees:
    dept = x["department"]
    if dept not in departments:
        departments[dept] = {
            "total": 0,
            "count": 0
        }
    departments[dept]["total"] += x["salary"]
    departments[dept]["count"] += 1
answer = {}
for dept in departments:
    answer[dept] = departments[dept]["total"] / departments[dept]["count"]
ordered = sorted(answer, key=answer.get, reverse=True)[:1]
for dept in ordered:
    print(dept, answer[dept])

# Day 29 - Test Q4

products = [
    {"name": "Laptop", "revenue": 50000, "cost": 35000},
    {"name": "Phone", "revenue": 40000, "cost": 25000},
    {"name": "Tablet", "revenue": 30000, "cost": 18000},
    {"name": "Monitor", "revenue": 20000, "cost": 10000},
    {"name": "Keyboard", "revenue": 10000, "cost": 4000}
]

# Calculate the profit margin (%) for each product.
# Find the top 3 products based on profit margin.
# Print their names and profit margins (rounded to 2 decimal places).

# Expected output:
# Keyboard: 60.00%
# Monitor: 50.00%
# Phone: 37.50%

profit_margin = {}
for x in products:
    profit_margin[x["name"]] = (x["revenue"] - x["cost"]) / x["revenue"] * 100
top_3 = sorted(profit_margin, key=profit_margin.get, reverse=True)[:3]
for x in top_3:
    print(x, round(profit_margin[x], 2))

# Day 29 - Test Q5

transactions = [
    {"department": "IT", "revenue": 10000, "cost": 6000, "status": "approved"},
    {"department": "HR", "revenue": 8000, "cost": 5000, "status": "approved"},
    {"department": "IT", "revenue": 12000, "cost": 7000, "status": "approved"},
    {"department": "Finance", "revenue": 15000, "cost": 9000, "status": "approved"},
    {"department": "HR", "revenue": 5000, "cost": 3000, "status": "rejected"},
    {"department": "Finance", "revenue": 10000, "cost": 5000, "status": "approved"},
    {"department": "IT", "revenue": 6000, "cost": 4000, "status": "rejected"}
]

# Calculate total revenue and total profit for each department.
# Only include approved transactions.
# Calculate the profit margin (%) for each department.
# Sort departments by profit margin (highest first).
# Print all departments and their profit margins rounded to 2 decimal places.

# Expected output:
# Finance: 44.00%
# IT: 40.91%
# HR: 37.50%

departments = {}
for x in transactions:
    dept = x["department"]
    if x["status"] == "approved":
        if dept not in departments:
            departments[dept] = {
                "rev": 0,
                "cost": 0
            }
        departments[dept]["rev"] += x["revenue"]
        departments[dept]["cost"] += x["cost"]
for dept in departments:
    departments[dept]["profit_margin"] = (
        departments[dept]["rev"] - departments[dept]["cost"]
    ) / departments[dept]["rev"] * 100
ordered = sorted(
    departments,
    key=lambda x: (-departments[x]["profit_margin"], x)
)
for dept in ordered:
    print(dept, round(departments[dept]["profit_margin"], 2))