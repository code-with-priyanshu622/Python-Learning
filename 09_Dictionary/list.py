### Explanation

# A dictionary can store a list as its value. This is useful when a single key is associated with multiple values.

# ------------------------------------------------------------
# A List in a Dictionary
# ------------------------------------------------------------

student = {
    "name": "Rahul",
    "course": "BCA",
    "skills": ["Python", "SQL", "Excel", "Git"]
}

print(f"Student Name : {student['name']}")
print(f"Course       : {student['course']}")

print("\nSkills:")

for skill in student["skills"]:
    print(f"- {skill}")