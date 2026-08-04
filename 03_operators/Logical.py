# ============================================================
#                 Logical Operators in Python
# ============================================================
# Logical operators are used to combine two or more conditions.
# They always return a Boolean value: True or False.
# Python provides three logical operators: and, or, and not.

age = 22
has_license = True

# AND Operator
# Returns True only if both conditions are True.
print(f"Can drive (and): {age >= 18 and has_license}")

# OR Operator
# Returns True if at least one condition is True.
is_student = False
print(f"Eligible for discount (or): {age < 18 or is_student}")

# NOT Operator
# Reverses the Boolean value.
is_logged_in = False
print(f"Login Status (not): {not is_logged_in}")

# Using multiple conditions
marks = 85
attendance = 90

print(f"Eligible for exam: {marks >= 40 and attendance >= 75}")