# Day 27 - Practice 1

employees = [
    {"name": "Alex", "department": "IT", "salary": 75000},
    {"name": "Ben", "department": "HR", "salary": 60000},
    {"name": "Chris", "department": "IT", "salary": 85000},
    {"name": "David", "department": "HR", "salary": 65000},
    {"name": "Emma", "department": "Sales", "salary": 70000}
]

# Create a function named calculate_average_salary.
# Calculate the average salary for each department.
# Return a dictionary containing department names and average salaries.
# Do not use any external libraries.

# Expected output:
# {
#     "IT": 80000,
#     "HR": 62500,
#     "Sales": 70000
# }

def calculate_average_salary(employees):
    result = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in result:
            result[dept] = {
                "total": 0,
                "count": 0
            }
        result[dept]["total"] += employee["salary"]
        result[dept]["count"] += 1
        result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
    answer = {}
    for dept in result:
        answer[dept] = result[dept]["average"]
    return answer
print(calculate_average_salary(employees))

# Day 27 - Practice 2

transactions = [
    {"department": "IT", "amount": 5000, "status": "approved"},
    {"department": "HR", "amount": 3000, "status": "approved"},
    {"department": "IT", "amount": 2000, "status": "rejected"},
    {"department": "Sales", "amount": 4000, "status": "approved"},
    {"department": "HR", "amount": 1000, "status": "rejected"},
    {"department": "IT", "amount": 6000, "status": "approved"},
    {"department": "Sales", "amount": 2000, "status": "approved"}
]

# 1. Create a function named get_approved_transactions.
# Return only transactions with status "approved".

# 2. Create a function named calculate_department_totals.
# Use get_approved_transactions() inside this function.
# Calculate the total approved amount for each department.
# Return a dictionary.

# Expected output:
# {
#     "IT": 11000,
#     "HR": 3000,
#     "Sales": 6000
# }

def get_approved_transactions(transactions):
    result = []
    for transaction in transactions:
        if transaction["status"] == "approved":
            result.append(transaction)
    return result

def calculate_department_totals(transactions):
    approved_transactions = get_approved_transactions(transactions)
    result = {}
    for transaction in approved_transactions:
        dept = transaction["department"]
        if dept not in result:
            result[dept] = 0
        result[dept] += transaction["amount"]
    return result

print(calculate_department_totals(transactions))

# Day 27 - Test Q1

expenses = [
    {"department": "IT", "amount": 5000, "status": "approved"},
    {"department": "HR", "amount": 3000, "status": "approved"},
    {"department": "IT", "amount": 2000, "status": "rejected"},
    {"department": "Sales", "amount": 4000, "status": "approved"},
    {"department": "HR", "amount": 1000, "status": "approved"},
    {"department": "IT", "amount": 6000, "status": "approved"},
    {"department": "Sales", "amount": 2000, "status": "rejected"}
]

# 1. Create a function named filter_approved.
# Return only transactions with status "approved".

# 2. Create a function named calculate_department_expenses.
# Use filter_approved() inside this function.
# Calculate the total approved expense for each department.
# Return a dictionary.

# Expected output:
# {
#     "IT": 11000,
#     "HR": 4000,
#     "Sales": 4000
# }

def filter_approved(expenses):
    result = []
    for expense in expenses:
        if expense["status"] == "approved":
            result.append(expense)
    return result

def calculate_department_expenses(expenses):
    approved_expenses = filter_approved(expenses)
    result = {}
    for expense in approved_expenses:
        dept = expense["department"]
        if dept not in result:
            result[dept] = 0
        result[dept] += expense["amount"]
    return result

print(calculate_department_expenses(expenses))

# Day 27 - Test Q2

employees = [
    {"name": "Alex", "department": "IT", "salary": 80000},
    {"name": "Ben", "department": "HR", "salary": 60000},
    {"name": "Chris", "department": "IT", "salary": 100000},
    {"name": "David", "department": "HR", "salary": 70000},
    {"name": "Emma", "department": "Sales", "salary": 90000},
    {"name": "Frank", "department": "Sales", "salary": 70000}
]

# Create a function named calculate_department_stats.
# Calculate the total salary, employee count, and average salary
# for each department.
# Return a nested dictionary.

# Expected output:
# {
#     "IT": {"total": 180000, "count": 2, "average": 90000},
#     "HR": {"total": 130000, "count": 2, "average": 65000},
#     "Sales": {"total": 160000, "count": 2, "average": 80000}
# }

def calculate_department_stats(employees):
    result = {}
    for employee in employees:
        dept = employee["department"]
        if dept not in result:
            result[dept] = {
                "total": 0,
                "count": 0,
                "average": 0
            }
        result[dept]["total"] += employee["salary"]
        result[dept]["count"] += 1
        result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
    return result

print(calculate_department_stats(employees))

# Day 27 - Test Q3

transactions = [
    {"category": "Food", "amount": 120, "status": "paid"},
    {"category": "Transport", "amount": 50, "status": "paid"},
    {"category": "Food", "amount": 80, "status": "unpaid"},
    {"category": "Shopping", "amount": 200, "status": "paid"},
    {"category": "Transport", "amount": 30, "status": "paid"},
    {"category": "Food", "amount": 100, "status": "paid"},
    {"category": "Shopping", "amount": 150, "status": "unpaid"}
]

# Create a function named get_paid_transactions.
# Return only transactions with status "paid".

# Create another function named calculate_paid_summary.
# Use get_paid_transactions() inside this function.
# Calculate the total amount and transaction count for each category.
# Return a nested dictionary.

# Expected output:
# {
#     "Food": {"total": 220, "count": 2},
#     "Transport": {"total": 80, "count": 2},
#     "Shopping": {"total": 200, "count": 1}
# }

def get_paid_transactions(transactions):
    result = []
    for transaction in transactions:
        if transaction["status"] == "paid":
            result.append(transaction)
    return result

def calculate_paid_summary(transactions):
    paid_transactions = get_paid_transactions(transactions)
    result = {}
    for transaction in paid_transactions:
        category = transaction["category"]
        if category not in result:
            result[category] = {
                "total": 0,
                "count": 0
            }
        result[category]["total"] += transaction["amount"]
        result[category]["count"] += 1
    return result

print(calculate_paid_summary(transactions))

# Day 27 - Test Q4

sales = [
    {"employee": "Alex", "department": "IT", "sales": 12000},
    {"employee": "Ben", "department": "HR", "sales": 8000},
    {"employee": "Chris", "department": "IT", "sales": 15000},
    {"employee": "David", "department": "HR", "sales": 10000},
    {"employee": "Emma", "department": "Sales", "sales": 20000},
    {"employee": "Frank", "department": "Sales", "sales": 18000}
]

# Create a function named calculate_sales_by_department.
# Calculate the total sales and employee count for each department.
# Also calculate the average sales for each department.
# Return a nested dictionary.

# Create another function named get_top_department.
# Use calculate_sales_by_department() inside this function.
# Return the department with the highest total sales.

# Expected output:
# Top department: Sales
# Total sales: 38000

def calculate_sales_by_department(sales):
    result = {}
    for sale in sales:
        dept = sale["department"]
        if dept not in result:
            result[dept] = {
                "total": 0,
                "count": 0
            }
        result[dept]["total"] += sale["sales"]
        result[dept]["count"] += 1
        result[dept]["average"] = result[dept]["total"] / result[dept]["count"]
    return result

def get_top_department(sales):
    sales_by_department = calculate_sales_by_department(sales)
    largest = 0
    name = ""
    for dept in sales_by_department:
        if sales_by_department[dept]["total"] > largest:
            largest = sales_by_department[dept]["total"]
            name = dept
    return("Top department:", name, "Total sales:", largest)

print(get_top_department(sales))

# Day 27 - Test Q5

transactions = [
    {"department": "IT", "amount": 5000, "status": "approved"},
    {"department": "HR", "amount": 3000, "status": "approved"},
    {"department": "IT", "amount": 2000, "status": "rejected"},
    {"department": "Sales", "amount": 8000, "status": "approved"},
    {"department": "HR", "amount": 4000, "status": "approved"},
    {"department": "IT", "amount": 7000, "status": "approved"},
    {"department": "Sales", "amount": 2000, "status": "rejected"}
]

# 1. Create a function named filter_approved.
# Return only approved transactions.

# 2. Create a function named analyze_departments.
# Use filter_approved() inside this function.
# Calculate the following for each department:
# - Total approved amount
# - Number of approved transactions
# - Average approved amount

# 3. Create a function named get_top_department.
# Use analyze_departments() inside this function.
# Return the department with the highest total approved amount.

# Expected output:
# Top department: IT
# Total approved amount: 12000

def filter_approved(transactions):
    result = []
    for transaction in transactions:
        if transaction["status"] == "approved":
            result.append(transaction)
    return result

def analyze_departments(transactions):
    approved_transactions = filter_approved(transactions)
    result = {}
    for transaction in approved_transactions:
        dept = transaction["department"]
        if dept not in result:
            result[dept] = {
                "total_approved": 0,
                "count_approved": 0,
            }
        result[dept]["total_approved"] += transaction["amount"]
        result[dept]["count_approved"] += 1
        result[dept]["average_approved"] = result[dept]["total_approved"] / result[dept]["count_approved"]
    return result

def get_top_department(transactions):
    departments = analyze_departments(transactions)
    highest = 0
    name = ""
    for dept in departments:
        if departments[dept]["total_approved"] > highest:
            highest = departments[dept]["total_approved"]
            name = dept
    return("Top department:", name, "Total approved amount:", highest)

print(get_top_department(transactions))
