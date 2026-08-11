# ============================================================
# Python Dictionaries
# ============================================================

# ------------------------------------------------------------
# 1. A Simple Dictionary
# ------------------------------------------------------------

student = {
    "name": "Raj",
    "cgpa": 87.98
}

print(student["name"])
print(student["cgpa"])


# ------------------------------------------------------------
# 2. Accessing Values in a Dictionary
# ------------------------------------------------------------

teacher = {
    "name": "Horesh"
}

print(teacher["name"])


# ------------------------------------------------------------
# 3. Adding New Key-Value Pairs
# ------------------------------------------------------------

staff = {
    "name": "James",
    "subject": "Python"
}

print(staff)

# Add new information
staff["experience"] = "3 Years"
staff["city"] = "Noida"

print(staff)


# ------------------------------------------------------------
# 4. Starting with an Empty Dictionary
# ------------------------------------------------------------

employee = {}

employee["name"] = "Boby"
employee["pincode"] = 45355

print(employee)


# ------------------------------------------------------------
# 5. Modifying Dictionary Values
# ------------------------------------------------------------

location = {
    "city": "Noida"
}

print(f"Current City: {location['city']}")

# Update the city name
location["city"] = "Greater Noida"

print(f"Updated City: {location['city']}")


# ------------------------------------------------------------
# 6. Practical Example
# Updating Account Balance
# ------------------------------------------------------------

account = {
    "balance": 1000,
    "account_type": "savings"
}

print(f"Current Balance: ₹{account['balance']}")

# Decide bonus based on account type
if account["account_type"] == "student":
    bonus = 100

elif account["account_type"] == "savings":
    bonus = 200

else:
    bonus = 300

# Update balance
account["balance"] += bonus

print(f"Updated Balance: ₹{account['balance']}")


# ------------------------------------------------------------
# 7. Removing Key-Value Pairs
# ------------------------------------------------------------

student = {
    "name": "Raj",
    "cgpa": 8.79,
    "course": "BCA"
}

print(student)

# Remove the course key
del student["course"]

print(student)

# ------------------------------------------------------------
# 8. A Dictionary of Similar Objects
# ------------------------------------------------------------

student_courses = {
    "Raj": "Data Science",
    "Amit": "Cyber Security",
    "Neha": "Web Development",
    "Priya": "Artificial Intelligence"
}

print(f"Raj is learning {student_courses['Raj']}.")
print(f"Priya is learning {student_courses['Priya']}.")
# ------------------------------------------------------------
# 9. Using get() to Access Values
# ------------------------------------------------------------

student = {
    "name": "Raj",
    "course": "BCA"
}

# Access an existing key
print(student.get("name"))

# Access a missing key
print(student.get("cgpa"))

# Access a missing key with a default value
print(student.get("cgpa", "CGPA not available"))
