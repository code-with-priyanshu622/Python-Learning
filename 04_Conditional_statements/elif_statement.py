
# ------------------------------------------------------------
# Multiple elif Blocks
# ------------------------------------------------------------
# Checks conditions one by one until a match is found.

age = 45

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20

print(f"Ticket Price: ${price}")


# ------------------------------------------------------------
# Omitting the else Block
# ------------------------------------------------------------
# Use this approach when an else block is not required.

age = 70

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20

print(f"Senior Citizen Ticket: ${price}")
