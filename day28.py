# Day 28 - Data Processing with Functions

# Day 28 - Practice 1

transactions = [
    {"department": "Sales", "amount": 1200, "status": "approved"},
    {"department": "IT", "amount": 2000, "status": "approved"},
    {"department": "Sales", "amount": 800, "status": "pending"},
    {"department": "IT", "amount": 1500, "status": "approved"},
    {"department": "HR", "amount": 900, "status": "approved"},
    {"department": "Sales", "amount": 1800, "status": "approved"}
]

# Create a function named get_approved_transactions.
# It should receive a list of transactions.
# Return only transactions with status "approved".

# Create another function named calculate_total.
# It should receive a list of transactions.
# Return the sum of their amounts.

# Use both functions together to calculate
# the total amount of approved transactions.

# Expected output:
# 7400

def get_approved_transactions(transactions):
    result = []
    for transaction in transactions:
        if transaction["status"] == "approved":
            result.append(transaction)
    return result

def calculate_total(transactions):
    total = 0
    for transaction in transactions:
        total += transaction["amount"]
    return total

approved_transactions = get_approved_transactions(transactions)
total_approved = calculate_total(approved_transactions)
print(total_approved)

# Day 28 - Practice 2

sales = [
    {"department": "Sales", "amount": 1200},
    {"department": "IT", "amount": 2000},
    {"department": "Sales", "amount": 1800},
    {"department": "IT", "amount": 1500},
    {"department": "HR", "amount": 900},
    {"department": "Sales", "amount": 1000},
    {"department": "HR", "amount": 1100}
]

# Create a function named calculate_department_totals.
# It should receive a list of sales.
# Calculate the total amount for each department.
# Return a dictionary containing department totals.

# Create another function named find_largest_department.
# It should receive the department totals dictionary.
# Return the department with the highest total amount.

# Use both functions together.

# Expected output:
# {'Sales': 4000, 'IT': 3500, 'HR': 2000}
# Sales

def calculate_department_totals(sales):
    result = {}
    for sale in sales:
        dept = sale["department"]
        if dept not in result:
            result[dept] = 0
        result[dept] += sale["amount"]
    return result

print(calculate_department_totals(sales))

def find_largest_department(sales):
    department_totals = calculate_department_totals(sales)
    largest = 0
    name = ""
    for dept, data in department_totals.items():
        if data > largest:
            largest = data
            name = dept
    return(name)

print(find_largest_department(sales))

# Day 28 - Practice 3

employees = [
    {"department": "IT", "salary": 90000},
    {"department": "IT", "salary": 80000},
    {"department": "HR", "salary": 60000},
    {"department": "HR", "salary": 70000},
    {"department": "Sales", "salary": 85000},
    {"department": "Sales", "salary": 95000}
]

# Create a function named calculate_department_averages.
# Calculate the average salary for each department.
# Return a dictionary containing department averages.

# Create another function named filter_high_salary_departments.
# It should receive the department averages dictionary.
# Return departments with an average salary of 85000 or higher.

# Use both functions together.

# Expected output:
# {'IT': 85000.0, 'HR': 65000.0, 'Sales': 90000.0}
# {'IT': 85000.0, 'Sales': 90000.0}

def calculate_department_averages(employees):
    departments = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in departments:
            departments[dept] = {
                "total": 0,
                "count": 0
            }
        departments[dept]["total"] += employee["salary"]
        departments[dept]["count"] += 1
        departments[dept]["average"] = departments[dept]["total"] / departments[dept]["count"]
    result = {}
    for dept in departments:
        result[dept] = departments[dept]["average"]
    return result

def filter_high_salary_departments(department_averages):
    result = {}
    for dept, data in department_averages.items():
        if data >= 85000:
            result[dept] = data
    return result

department_averages = calculate_department_averages(employees)
print(department_averages)

high_salary_departments = filter_high_salary_departments(department_averages)
print(high_salary_departments)

# Day 28 - Test 1

transactions = [
    {"department": "IT", "amount": 2500, "status": "approved"},
    {"department": "HR", "amount": 1200, "status": "approved"},
    {"department": "IT", "amount": 1800, "status": "pending"},
    {"department": "Sales", "amount": 3000, "status": "approved"},
    {"department": "HR", "amount": 800, "status": "rejected"},
    {"department": "IT", "amount": 1500, "status": "approved"},
    {"department": "Sales", "amount": 2000, "status": "approved"}
]

# Create a function named calculate_approved_totals.
# Calculate the total approved transaction amount for each department.
# Return a dictionary containing department totals.

# Create another function named find_top_department.
# It should receive the department totals dictionary.
# Return the department with the highest approved total.

# Use both functions together.

# Expected output:
# {'IT': 4000, 'HR': 1200, 'Sales': 5000}
# Sales

def calculate_approved_totals(transactions):
    result = {}
    for transaction in transactions:
        dept = transaction["department"]
        if dept not in result:
            result[dept] = 0
        if transaction["status"] == "approved":
            result[dept] += transaction["amount"]
    return result

def find_top_department(department_totals):
    largest = 0
    name = ""
    for dept, total in department_totals.items():
        if total > largest:
            largest = total
            name = dept
    return name

department_totals = calculate_approved_totals(transactions)
print(department_totals)

top_department = find_top_department(department_totals)
print(top_department)

# Day 28 - Test 2

employees = [
    {"name": "Alice", "department": "IT", "salary": 90000},
    {"name": "Bob", "department": "HR", "salary": 60000},
    {"name": "Charlie", "department": "IT", "salary": 80000},
    {"name": "David", "department": "Sales", "salary": 70000},
    {"name": "Emma", "department": "HR", "salary": 80000},
    {"name": "Frank", "department": "Sales", "salary": 90000},
    {"name": "Grace", "department": "IT", "salary": 100000}
]

# Create a function named calculate_department_averages.
# Calculate the average salary for each department.
# Return a dictionary containing department averages.

# Create another function named find_highest_average.
# It should receive the department averages dictionary.
# Return the department with the highest average salary.

# Use both functions together.

# Expected output:
# {'IT': 90000.0, 'HR': 70000.0, 'Sales': 80000.0}
# IT

def calculate_department_averages(employees):
    departments = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in departments:
            departments[dept] = {
                "total": 0,
                "count": 0
            }
        departments[dept]["total"] += employee["salary"]
        departments[dept]["count"] += 1
        departments[dept]["average"] = departments[dept]["total"] / departments[dept]["count"]
    result = {}
    for dept in departments:
        result[dept] = departments[dept]["average"]
    return result

def find_high_average(department_averages):
    highest = 0
    name = ""
    for dept, data in department_averages.items():
        if data > highest:
            highest = data
            name = dept
    return name

department_averages = calculate_department_averages(employees)
print(department_averages)

high_average = find_high_average(department_averages)
print(high_average)

# Day 28 - Test 3

invoices = [
    {"department": "IT", "amount": 3000, "paid": True},
    {"department": "HR", "amount": 1500, "paid": False},
    {"department": "IT", "amount": 2000, "paid": False},
    {"department": "Sales", "amount": 4000, "paid": True},
    {"department": "HR", "amount": 2500, "paid": False},
    {"department": "Sales", "amount": 1000, "paid": True},
    {"department": "IT", "amount": 1000, "paid": True}
]

# Create a function named calculate_unpaid_totals.
# Calculate the total unpaid invoice amount for each department.
# Return a dictionary containing department totals.

# Create another function named find_departments_over_limit.
# It should receive the department totals dictionary.
# Return departments with unpaid totals greater than 2000.

# Use both functions together.

# Expected output:
# {'IT': 2000, 'HR': 4000, 'Sales': 0}
# {'HR': 4000}

def calculate_unpaid_totals(invoices):
    result = {}
    for invoice in invoices:
        dept = invoice["department"]
        if dept not in result:
            result[dept] = 0
        if not invoice["paid"]:
            result[dept] += invoice["amount"]
    return result

def find_departments_over_limit(department_totals):
    result = {}
    for dept, data in department_totals.items():
        if data > 2000:
            result[dept] = data
    return result

department_totals = calculate_unpaid_totals(invoices)
print(department_totals)

departments_over_limit = find_departments_over_limit(department_totals)
print(departments_over_limit)

# Day 28 - Test 4

transactions = [
    {"department": "IT", "amount": 3000, "status": "approved"},
    {"department": "HR", "amount": 1500, "status": "approved"},
    {"department": "IT", "amount": 2000, "status": "approved"},
    {"department": "Sales", "amount": 4000, "status": "pending"},
    {"department": "HR", "amount": 2500, "status": "approved"},
    {"department": "Sales", "amount": 1000, "status": "approved"},
    {"department": "IT", "amount": 1000, "status": "rejected"}
]

# Create a function named calculate_department_stats.
# Calculate the total approved amount and the number of approved
# transactions for each department.
# Return a nested dictionary with "total" and "count".

# Create another function named find_departments_with_high_average.
# It should receive the department statistics dictionary.
# Calculate the average approved transaction amount.
# Return departments with an average greater than 2000.

# Use both functions together.

# Expected output:
# {
#     'IT': {'total': 5000, 'count': 2},
#     'HR': {'total': 4000, 'count': 2},
#     'Sales': {'total': 1000, 'count': 1}
# }

# {'IT': 2500.0}

def calculate_department_stats(transactions):
    result = {}
    for transaction in transactions:
        dept = transaction["department"]
        if dept not in result:
            result[dept] = {
                "total": 0,
                "count": 0
            }
        if transaction["status"] == "approved":
            result[dept]["total"] += transaction["amount"]
            result[dept]["count"] += 1
    return result

def find_departments_with_high_average(department_statistics):
    result = {}
    for dept, data in department_statistics.items():
        result[dept] = data["total"] / data["count"]
    answer = {}
    for dept, data in result.items():
        if data > 2000:
            answer[dept] = data
    return answer

department_statistics = calculate_department_stats(transactions)
print(department_statistics)

departments_with_high_average = find_departments_with_high_average(department_statistics)
print(departments_with_high_average)

# Day 28 - Test 5

employees = [
    {"name": "Alice", "department": "IT", "salary": 95000, "performance": 90},
    {"name": "Bob", "department": "HR", "salary": 65000, "performance": 75},
    {"name": "Charlie", "department": "IT", "salary": 85000, "performance": 85},
    {"name": "David", "department": "Sales", "salary": 75000, "performance": 80},
    {"name": "Emma", "department": "HR", "salary": 75000, "performance": 90},
    {"name": "Frank", "department": "Sales", "salary": 95000, "performance": 95},
    {"name": "Grace", "department": "IT", "salary": 105000, "performance": 95},
    {"name": "Henry", "department": "Sales", "salary": 85000, "performance": 85}
]

# Create a function named calculate_department_stats.
# Calculate the total salary, employee count, and average performance
# for each department.
# Return a nested dictionary.

# Create another function named filter_top_departments.
# It should receive the department statistics dictionary.
# Return departments that meet BOTH conditions:
# 1. Average performance is 85 or higher.
# 2. Average salary is 90000 or higher.

# Use both functions together.

# Expected output:
# {
#     'IT': {'total_salary': 285000, 'count': 3, 'average_performance': 90.0},
#     'HR': {'total_salary': 140000, 'count': 2, 'average_performance': 82.5},
#     'Sales': {'total_salary': 255000, 'count': 3, 'average_performance': 86.6666666667}
# }

# {
#     'IT': {'average_salary': 95000.0, 'average_performance': 90.0}
# }

def calculate_department_stats(employees):
    result = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in result:
            result[dept] = {
                "total_salary": 0,
                "count": 0, 
                "total_performance": 0
            }
        result[dept]["total_salary"] += employee["salary"]
        result[dept]["count"] += 1
        result[dept]["total_performance"] += employee["performance"]
    answer = {}
    for dept in result:
        answer[dept] = {
            "total_salary": result[dept]["total_salary"],
            "count": result[dept]["count"],
            "average_performance": result[dept]["total_performance"] / result[dept]["count"]
        }
    return answer

def filter_top_departments(department_statistics):
    result = {}
    for dept, data in department_statistics.items():
        if data["average_performance"] >= 85 and data["total_salary"] / data["count"] >= 90000:
            result[dept] = {
                "average_salary": data["total_salary"] / data["count"],
                "average_performance": data["average_performance"]
            }
    return result

department_statistics = calculate_department_stats(employees)
print(department_statistics)

top_departments = filter_top_departments(department_statistics)
print(top_departments)