# ============================================================
#                 Arithmetic Operators in Python
# ============================================================
# Arithmetic operators are used to perform mathematical operations
# on numeric values. Python supports addition, subtraction,
# multiplication, division, exponentiation, modulus, and floor division.

# Basic Arithmetic Operations
num1 = 5
num2 = 6

print(f"Addition: {num1 + num2}")
print(f"Subtraction: {num1 - num2}")
print(f"Multiplication: {num1 * num2}")
print(f"Division: {num1 / num2}")

# Exponentiation (**)
# The exponentiation operator raises a number to the power of another number.
base = 3
exponent = 3
print(f"Exponentiation: {base ** exponent}")

# Parentheses
# Parentheses are used to control the order of evaluation in mathematical expressions.
print(f"With Parentheses: {(base + exponent) * 4}")
print(f"Without Parentheses: {base + exponent * 4}")

# Underscores in Numeric Literals
# Underscores improve the readability of large numbers.
# They are ignored by Python during execution.
universe_age = 14_000_000_000
print(f"Universe Age: {universe_age}")

# Multiple Assignment
# Multiple variables can be assigned values in a single statement.
x, y, z = 7, 5, 3
print(f"Values: x = {x}, y = {y}, z = {z}")

# Constants
# By convention, constant variable names are written in uppercase.
# Constants represent values that should not be modified.
MAX_CONNECTIONS = 5000
print(f"Maximum Connections: {MAX_CONNECTIONS}")