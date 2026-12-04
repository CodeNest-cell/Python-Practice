# Day 14 - List Comprehensions

numbers = [10, 20, 30, 40, 50]

result = [number * 2 for number in numbers]

print(result)

# Day 14 - Practice 1

prices = [10, 20, 30, 40, 50]

# Given the following list, create a new list containing each number multiplied by 3.

result = [price * 3 for price in prices]

print(result)

# Day 14 - Practice 2

prices = [20, 45, 60, 80, 35, 100]

# Given the following list, create a new list containing only prices greater than 50.

result = [price for price in prices if price > 50]

print(result)

# Day 14 - Practice 3

prices = [20, 40, 60, 80, 100]

# Given the following list, create a new list containing the prices 
# multiplied by 1.1, but only when the original price is greater than 50.

result = [price * 1.1 for price in prices if price > 50]
print(result)

# Day 14 - Practice 4

prices = [20, 40, 60, 80, 100]

# Given the following list, create a new list using these rules:
# - If the price is greater than 50, multiply it by 1.1.
# - Otherwise, multiply it by 0.9.

result = [price * 1.1 if price > 50 else price * 0.9 for price in prices]
print(result)

# Day 14 - Practice 5

employees = [
    {"name": "John", "salary": 65000},
    {"name": "Sarah", "salary": 85000},
    {"name": "Mike", "salary": 72000},
    {"name": "Emma", "salary": 55000},
    {"name": "David", "salary": 95000}
]

# Given the following employee data, create a list containing the names of employees 
# whose salaries are greater than 70,000.

high_earners = [employee["name"] for employee in employees if employee["salary"] > 70000]
print(high_earners)

# Day 14 - Practice 6

stores = [
    {"name": "A", "revenue": 40000, "cost": 25000},
    {"name": "B", "revenue": 80000, "cost": 50000},
    {"name": "C", "revenue": 60000, "cost": 35000},
    {"name": "D", "revenue": 30000, "cost": 20000},
    {"name": "E", "revenue": 100000, "cost": 65000}
]

# Create a list containing the profit of each store, 
# but only include stores with revenue greater than 50,000.

profits = [store["revenue"] - store["cost"] for store in stores if store["revenue"] > 50000]
print(profits)

# Day 14 - Practice 7

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 90000},
    {"name": "Mike", "department": "IT", "salary": 65000},
    {"name": "Emma", "department": "IT", "salary": 95000},
    {"name": "David", "department": "Finance", "salary": 75000}
]

# Create a list of employee names who meet BOTH conditions:
# 1. Their department is "IT".
# 2. Their salary is greater than 70,000.

qualified_employees = [employee["name"] for employee in employees if employee["department"] == "IT" and employee["salary"] > 70000]
print(qualified_employees)

# Day 14 - Practice 8

employees = [
    {"name": "John", "salary": 60000},
    {"name": "Sarah", "salary": 85000},
    {"name": "Mike", "salary": 75000},
    {"name": "Emma", "salary": 95000}
]

# Create a list of dictionaries containing each employee's name and annual bonus. 
# Only include employees whose salary is at least 70,000.
# Calculate the bonus as 10% of salary.
# Each dictionary must contain "name" and "bonus".

bonus_data = [
    {"name": employee["name"], "bonus": employee["salary"] * 0.1}
    for employee in employees
    if employee["salary"] >= 70000
]
print(bonus_data)

# Day 14 - Practice 9

stores = [
    {"name": "A", "revenue": 100000, "cost": 80000},
    {"name": "B", "revenue": 150000, "cost": 90000},
    {"name": "C", "revenue": 80000, "cost": 60000},
    {"name": "D", "revenue": 200000, "cost": 140000}
]

# Create a list of dictionaries containing the names and profit margins of stores. 
# Only include stores with a profit margin of at least 20%.

profitable_stores = [{"name": store["name"], "profit_margin": (store["revenue"] - store["cost"])/store["revenue"] * 100}
                     for store in stores
                     if (store["revenue"] - store["cost"])/store["revenue"] * 100 >= 20]
print(profitable_stores)

# Day 14 - Practice 10

employees = [
    {"name": "John", "department": "IT", "salary": 80000},
    {"name": "Sarah", "department": "HR", "salary": 95000},
    {"name": "Mike", "department": "IT", "salary": 75000},
    {"name": "Emma", "department": "Finance", "salary": 110000},
    {"name": "David", "department": "IT", "salary": 90000},
    {"name": "Lisa", "department": "HR", "salary": 85000}
]

# Create a list of dictionaries containing the top 3 employees ranked by salary.
# Use sorted().
# Use List Comprehension to create a new list.
# Each dictionary must contain "name" and "salary".

top_3_employees = [
    {"name": employee["name"], "salary": employee["salary"]}
    for employee in sorted(
        employees,
        key=lambda x: x["salary"],
        reverse=True
    )[:3]
]
print(top_3_employees)