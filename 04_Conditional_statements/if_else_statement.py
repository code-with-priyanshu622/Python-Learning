# ============================================================
#              Conditional Statements in Python
# ============================================================
# Conditional statements are used to make decisions based on
# whether a condition is True or False.


# ------------------------------------------------------------
# if-else Statement
# ------------------------------------------------------------
# Executes one block if the condition is True,
# otherwise executes the else block.

age = 17

print("Voting Eligibility:")

if age >= 18:
    print("You are eligible to vote.")
    print("Please make sure you are registered.")
else:
    print("You are not eligible to vote yet.")
    print("You can register after turning 18.")


# ------------------------------------------------------------
# if-elif-else Statement
# ------------------------------------------------------------
# Used when there are multiple conditions.

age = 12

if age < 4:
    price = 0
elif age < 18:
    price = 25
else:
    price = 40

print(f"\nAdmission Fee: ${price}")

# ------------------------------------------------------------
# Testing Multiple Conditions
# ------------------------------------------------------------
# Each condition is checked independently.

requested_toppings = ["mushrooms", "extra cheese"]

print("\nPreparing Your Pizza...")

if "mushrooms" in requested_toppings:
    print("✔ Adding mushrooms")

if "pepperoni" in requested_toppings:
    print("✔ Adding pepperoni")

if "extra cheese" in requested_toppings:
    print("✔ Adding extra cheese")

print("🍕 Your pizza is ready!")

# ============================================================
#               Using if Statements with Lists
# ============================================================
# Conditional statements can also be used with lists.
# They help us check items while looping through a list.


# ------------------------------------------------------------
# Example 1: Adding all requested toppings
# ------------------------------------------------------------

requested_toppings = ["mushrooms", "green peppers", "extra cheese"]

print("Preparing Your Pizza:")
for topping in requested_toppings:
    print(f"Adding {topping}.")

print("Your pizza is ready!\n")


# ------------------------------------------------------------
# Example 2: Checking for an unavailable topping
# ------------------------------------------------------------

requested_toppings = ["mushrooms", "green peppers", "extra cheese"]

print("Preparing Your Pizza:")

for topping in requested_toppings:
    if topping == "green peppers":
        print("Sorry, green peppers are currently unavailable.")
    else:
        print(f"Adding {topping}.")

print("Your pizza is ready!\n")


# ------------------------------------------------------------
# Example 3: Checking if the list is empty
# ------------------------------------------------------------

requested_toppings = []

if requested_toppings:
    for topping in requested_toppings:
        print(f"Adding {topping}.")
    print("Your pizza is ready!")
else:
    print("No toppings selected. Your pizza will be plain.\n")


# ------------------------------------------------------------
# Example 4: Comparing two lists
# ------------------------------------------------------------
# Check whether each requested topping is available.

available_toppings = [
    "mushrooms",
    "olives",
    "green peppers",
    "pepperoni",
    "pineapple",
    "extra cheese"
]

requested_toppings = [
    "mushrooms",
    "french fries",
    "extra cheese"
]

print("Checking Toppings Availability:")

for topping in requested_toppings:
    if topping in available_toppings:
        print(f"✔ Adding {topping}.")
    else:
        print(f"✘ Sorry, {topping} is not available.")

print("\nYour pizza order is complete!")