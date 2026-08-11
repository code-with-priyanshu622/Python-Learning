# ------------------------------------------------------------
# A Dictionary in a Dictionary
# ------------------------------------------------------------

employees = {
    101: {
        "name": "Anjali",
        "department": "HR",
        "salary": 45000
    },
    102: {
        "name": "Rahul",
        "department": "IT",
        "salary": 60000
    },
    103: {
        "name": "Priya",
        "department": "Finance",
        "salary": 52000
    }
}

for emp_id, details in employees.items():
    print(f"\nEmployee ID : {emp_id}")
    print(f"Name        : {details['name']}")
    print(f"Department  : {details['department']}")
    print(f"Salary      : ₹{details['salary']}")