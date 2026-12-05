# Day 22 - Data cleaning & validation

# Day 22 - Practice 1

transactions = [
    {"department": "IT", "amount": 500},
    {"department": "HR"},
    {"department": "Sales", "amount": 300}
]

# 1. Loops through all transactions.
# 2. Gets the "amount" value safely using .get().
# 3. Skips transactions where "amount" is missing.
# 4. Calculates the total amount of valid transactions.
# 5. Prints the total.

total = 0
for transaction in transactions:
    amount = transaction.get("amount")
    if amount is None:
        continue
    total += amount
print(total)

# Day 22 - Practice 2

transactions = [
    {"department": "IT", "amount": "500"},
    {"department": "HR", "amount": ""},
    {"department": "Sales", "amount": "300"},
    {"department": "Marketing", "amount": "invalid"},
    {"department": "Finance"}
]

# 1. Loops through all transactions.
# 2. Gets the amount safely using .get().
# 3. Skips missing or empty amounts.
# 4. Converts valid amounts into integers.
# 5. Skips values that cannot be converted.
# 6. Calculates and prints the total.

total = 0
for transaction in transactions:
    amount = transaction.get("amount")
    if amount is None or amount == "":
        continue
    try:
        amount = int(transaction["amount"])
    except ValueError:
        continue
    total += amount
print(total)

# Day 22 - Practice 3

transactions = [
    {"department": "IT", "amount": "500"},
    {"department": "HR", "amount": "200"},
    {"department": "IT", "amount": "300"},
    {"department": "", "amount": "100"},
    {"department": "Sales", "amount": "invalid"},
    {"department": "HR", "amount": "150"},
    {"amount": "400"},
    {"department": "Sales", "amount": "250"}
]

# Creates an empty dictionary called result.
# Loops through all transactions.
# Skips transactions with missing or empty departments.
# Safely retrieves the amount using .get().
# Skips missing or empty amounts.
# Converts amounts into integers. Skip invalid values.
# Calculates the total amount and transaction count for each department.

result = {}
for transaction in transactions:
    dept = transaction.get("department")
    if dept is None or dept == "":
        continue
    amount = transaction.get("amount")
    if amount is None or amount == "":
        continue
    try:
        amount = int(transaction["amount"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = {
            "total_amount": 0,
            "transaction_count": 0
        }
    result[dept]["total_amount"] += amount
    result[dept]["transaction_count"] += 1
print(result)

# Day 22 - Test 1

transactions = [
    {"department": "IT", "amount": 500},
    {"department": "HR"},
    {"department": "Sales", "amount": 300},
    {"department": "Finance", "amount": None}
]

# 1. Loops through all transactions.
# 2. Safely retrieves "amount" using .get().
# 3. Skips transactions where amount is missing or None.
# 4. Calculates the total amount.
# 5. Prints the result.

total = 0
for transaction in transactions:
    amount = transaction.get("amount")
    if amount is None or amount == "":
        continue
    total += amount
print(total)

# Day 22 - Test 2

transactions = [
    {"department": "IT", "amount": "500"},
    {"department": "HR", "amount": "invalid"},
    {"department": "Sales", "amount": "300"},
    {"department": "Finance", "amount": ""},
    {"department": "Marketing", "amount": "200"}
]

# Loops through all transactions.
# Safely retrieves the amount using .get().
# Skips missing or empty amounts.
# Converts valid amounts into integers.
# Uses try-except to skip invalid values.
# Calculates and prints the total.

total = 0
for transaction in transactions:
    amount = transaction.get("amount")
    if amount is None or amount == "":
        continue
    try:
        amount = int(transaction["amount"])
    except ValueError:
        continue
    total += amount
print(total)

# Day 22 - Test 3

transactions = [
    {"department": "IT", "amount": "400"},
    {"department": "HR", "amount": "200"},
    {"department": "", "amount": "300"},
    {"department": "Sales", "amount": "invalid"},
    {"department": "IT", "amount": "100"},
    {"amount": "500"}
]

# 1. Creates an empty dictionary called result.
# 2. Skips transactions with missing or empty departments.
# 3. Skips missing, empty, or invalid amounts.
# 4. Converts valid amounts into integers.
# 5. Calculates the total amount for each department.
# 6. Prints the result.

result = {}
for transaction in transactions:
    dept = transaction.get("department")
    if dept is None or dept == "":
        continue
    amount = transaction.get("amount")
    if amount is None or amount == "":
        continue
    try:
        amount = int(transaction["amount"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = 0
    result[dept] += amount
print(result)

# Day 22 - Test 4

employees = [
    {"department": "IT", "salary": "5000"},
    {"department": "HR", "salary": "4000"},
    {"department": "IT", "salary": "6000"},
    {"department": "Sales", "salary": "invalid"},
    {"department": "HR"},
    {"department": "", "salary": "3000"}
]

# Creates an empty dictionary called result.
# Skips missing or empty departments.
# Skips missing or empty salaries.
# Converts valid salaries into integers.
# Skips invalid salaries using try-except.
# Calculates the total salary and employee count for each department.
# Prints the result.

result = {}
for employee in employees:
    dept = employee.get("department")
    if dept is None or dept == "":
        continue
    salary = employee.get("salary")
    if salary is None or salary == "":
        continue
    try:
        salary = int(employee["salary"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = {
            "total_salary": 0,
            "employee_count": 0
        }
    result[dept]["total_salary"] += salary
    result[dept]["employee_count"] += 1
print(result)

# Day 22 - Test 5

transactions = [
    {"department": "IT", "amount": "500", "paid": True},
    {"department": "HR", "amount": "200", "paid": False},
    {"department": "IT", "amount": "300", "paid": False},
    {"department": "Sales", "amount": "invalid", "paid": True},
    {"department": "", "amount": "100", "paid": True},
    {"department": "HR", "amount": "400", "paid": True},
    {"department": "Sales", "amount": "250", "paid": False},
    {"department": "IT", "paid": True}
]

# 1. Creates an empty dictionary called result.
# 2. Skips missing or empty departments.
# 3. Skips missing or empty amounts.
# 4. Converts amounts into integers and skips invalid values.
# 5. Creates the following dictionary structure for each department:
# {
#     "total_amount": 0,
#     "paid_amount": 0,
#     "unpaid_amount": 0,
#     "transaction_count": 0
# }
# 6. Updates the total amount.
# 7. If paid is True, adds the amount to paid_amount.
# 8. If paid is False, adds the amount to unpaid_amount.
# 9. Updates the transaction count.
# 10. Prints the result.

result = {}
for transaction in transactions:
    dept = transaction.get("department")
    if dept is None or dept == "":
        continue
    amount = transaction.get("amount")
    if amount is None or amount == "":
        continue
    try:
        amount = int(transaction["amount"])
    except ValueError:
        continue
    if dept not in result:
        result[dept] = {
            "total_amount": 0,
            "paid_amount": 0,
            "unpaid_amount": 0,
            "transaction_count": 0
        }
    result[dept]["total_amount"] += amount
    if transaction["paid"]:
        result[dept]["paid_amount"] += amount
    else:
        result[dept]["unpaid_amount"] += amount
    result[dept]["transaction_count"] += 1
print(result)