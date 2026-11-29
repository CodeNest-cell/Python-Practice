# day 8 - practice 1

# Create a dictionary named summary that stores the total salary and employee count for each department.

employees = [
    {"name": "John", "department": "IT", "salary": 60000},
    {"name": "Sarah", "department": "HR", "salary": 50000},
    {"name": "Mike", "department": "IT", "salary": 70000},
    {"name": "Anna", "department": "HR", "salary": 55000}
]

summary = {}

for employee in employees:
    dept = employee["department"]
    if dept not in summary:
        summary[dept] = {
            "total": 0,
            "count": 0
        }
    summary[dept]["total"] += employee["salary"]
    summary[dept]["count"] += 1

print(summary)

# day 8 - practice 2

# Using the summary dictionary from Question 1, create a new dictionary called averages.

# Expected output:
# {
#     "IT": 65000,
#     "HR": 52500
# }

averages = {}

for dept in summary:
    averages[dept] = summary[dept]['total'] / summary[dept]['count']

print(averages)

# day 8 - practice 3

# Using the averages dictionary, find the department with the highest average salary.

# Expected output:
# IT
# 65000

name = ""
largest = 0

for dept in averages:
    if averages[dept] > largest:
        name = dept
        largest = averages[dept]

print(name)
print(largest)

# day 8 - practice 4

# Find all departments with an average salary greater than or equal to 60,000.
# Using the averages dictionary, create a list called selected.

# Expected output:
# ["IT"]

selected = []

for dept in averages:
    if averages[dept] >= 60000:
        selected.append(dept)

print(selected)

# day 8 - practice 5

# Find the department with the lowest average salary.

# Using averages, find the department with the lowest average salary.

# Expected output:
# HR
# 52500

name = ""
lowest = float("inf")

for dept in averages:
    if averages[dept] < lowest:
        lowest = averages[dept]
        name = dept

print(name)
print(lowest)

# day 8 - practice 6

# Calculate the percentage difference between the highest and lowest average salaries.
# (Highest - Lowest) / Lowest * 100

# Expected output:
# 23.81%

highest = 0
lowest = float("inf")

for dept in averages:
    if averages[dept] < lowest:
        lowest = averages[dept]
    if averages[dept] > highest:
        highest = averages[dept]

print((highest - lowest) / lowest * 100)

# day 8 - practice 7

# Create a nested dictionary 'final_report' containing the average salary and 
# employee count for each department.

# Expected output:
# {
#     "IT": {"average": 65000, "employees": 2},
#     "HR": {"average": 52500, "employees": 2}
# }

# averages = {'IT': 65000.0, 'HR': 52500.0}

final_report = {}

for dept in summary:
    final_report[dept] = {
        "average": averages[dept],
        "employees": summary[dept]['count']
    }

print(final_report)

# day 8 - practice 8

# Calculate the total salary across all departments using dictionary 'summary'

# Expected output:
# 235000

total = 0
for dept in summary:
    total += summary[dept]['total']

print(total)

# day 8 - practice 9

# Using summary, find the department with the highest total salary.

# Expected output:
# IT
# 130000

name = ""
highest = 0

for dept in summary:
    if summary[dept]['total'] > highest:
        name = dept
        highest = summary[dept]['total']

print(name)
print(highest)

# day 8 - practice 10

# Find all departments with a total salary greater than 100,000.
# Create a list called selected.

# Expected output:
# ["IT", "HR"]

# summary = {'IT': {'total': 130000, 'count': 2}, 'HR': {'total': 105000, 'count': 2}}

selected = []

for dept in summary:
    if summary[dept]['total'] > 100000:
        selected.append(dept)

print(selected)

# day 8 - test 1

# Calculate the total sales and number of transactions for each store.
# Create a nested dictionary called summary.

# Expected output:
# {
#     "Sydney": {"total": 2500, "count": 3},
#     "Melbourne": {"total": 2000, "count": 2},
#     "Brisbane": {"total": 700, "count": 1}
# }

sales = [
    {"store": "Sydney", "amount": 1200},
    {"store": "Melbourne", "amount": 900},
    {"store": "Sydney", "amount": 800},
    {"store": "Brisbane", "amount": 700},
    {"store": "Melbourne", "amount": 1100},
    {"store": "Sydney", "amount": 500}
]

summary = {}

for sale in sales:
    store = sale["store"]
    if store not in summary:
        summary[store] = {
            "total": 0,
            "count": 0
        }
    summary[store]["total"] += sale["amount"]
    summary[store]["count"] += 1

print(summary)

# day 8 - test 2

# Calculate the average sales amount for each store.
# Using the summary dictionary, create a new dictionary called averages.

# Expected output:
# {
#     "Sydney": 833.33,
#     "Melbourne": 1000,
#     "Brisbane": 700
# }

averages = {}

for store in summary:
    averages[store] = summary[store]["total"] / summary[store]["count"]

print(averages)

# day 8 - test 3

# Find the store with the highest average sales amount.
# Using averages, find the store with the highest average.

# Expected output:
# Melbourne
# 1000

# averages = {'Sydney': 833.3333333333334, 'Melbourne': 1000.0, 'Brisbane': 700.0}

name = ""
highest = 0

for store in averages:
    if averages[store] > highest:
        name = store
        highest = averages[store]

print(name)
print(highest)

# day 8 - test 4

# Find all stores with an average sales amount greater than or equal to 800.
# Create a list called selected.

# Expected output:
# ["Sydney", "Melbourne"]

selected = []

for store in averages:
    if averages[store] >= 800:
        selected.append(store)

print(selected)

# day 8 - test 5

# Find the store with the lowest total sales amount.
# Using summary, find the store with the lowest total sales.

# Expected output:
# Brisbane
# 700

name = ""
lowest = float("inf")

for store in summary:
    if summary[store]['total'] < lowest:
        name = store
        lowest = summary[store]['total']

print(name)
print(lowest)

# day 8 - test 6

# Calculate the total sales amount across all stores.
# Using summary, calculate the total sales amount for all stores combined.

# Expected output:
# 5200

# summary = 
# {
#     "Sydney": {"total": 2500, "count": 3},
#     "Melbourne": {"total": 2000, "count": 2},
#     "Brisbane": {"total": 700, "count": 1}
# }

total = 0

for store in summary:
    total += summary[store]["total"]

print(total)

# day 8 - test 7

# Find all stores with more than 1 transaction and total sales greater than 1,000.
# Using summary, create a list called selected.

# Expected output:
# ["Sydney", "Melbourne"]

selected = []

for store in summary:
    if summary[store]["count"] > 1 and summary[store]["total"] > 1000:
        selected.append(store)

print(selected)

# day 8 - test 8

# Create a nested dictionary containing the average sales and transaction count for each store.
# Using summary and averages, create final_report.

# Expected output:
# {
#     "Sydney": {"average": 833.33, "transactions": 3},
#     "Melbourne": {"average": 1000, "transactions": 2},
#     "Brisbane": {"average": 700, "transactions": 1}
# } 

final_report = {}

for store in summary:
    final_report[store] = {
        "average": averages[store],
        "transactions": summary[store]["count"]
    }

print(final_report)

# day 8 - test 9

# Find the store with the highest total sales per transaction.
# Calculate the average sales per transaction for each store, then find the store with the highest value.

# Expected output:
# 
# 833.3333333333334

name = ""
highest = 0
for store in final_report:
    if final_report[store]["average"] > highest:
        name = store
        highest = final_report[store]["average"]

print(name)
print(highest)

# day 8 - test 10

# Calculate the percentage contribution of each store to total sales.
# Using summary, create a dictionary called contributions.
# Formula: Percentage contribution = Store total sales / Overall total sales × 100

# Expected output:
# {
#     "Sydney": 48.08,
#     "Melbourne": 38.46,
#     "Brisbane": 13.46
# }

# summary = 
# {
#     "Sydney": {"total": 2500, "count": 3},
#     "Melbourne": {"total": 2000, "count": 2},
#     "Brisbane": {"total": 700, "count": 1}
# }

# total = 5200

contributions = {}

for store in summary:
    contributions[store] = summary[store]["total"] / total * 100

print(contributions)