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