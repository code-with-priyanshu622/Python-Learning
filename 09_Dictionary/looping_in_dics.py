# ------------------------------------------------------------
# Looping Through All Key-Value Pairs
# ------------------------------------------------------------

student = {
    "name": "Raj",
    "course": "BCA",
    "cgpa": 8.79,
    "city": "Noida"
}

# Loop through all key-value pairs
for key, value in student.items():
    print(f"{key} : {value}")
    
# ------------------------------------------------------------
# Looping Through a Dictionary's Keys in a Particular Order
# ------------------------------------------------------------

employees = {
    "Rohit": "Developer",
    "Ankit": "Tester",
    "Zoya": "Designer",
    "Bhavna": "Manager"
}

for employee in sorted(employees.keys()):
    print(f"{employee} works as a {employees[employee]}.")
    
    
    
    
    
    