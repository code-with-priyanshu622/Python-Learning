# ============================================================
#             Conditional Statements in Python
# ============================================================
# Conditional statements are used to make decisions based on
# whether a condition is True or False.

# Comparing values in a list
cars = ["audi", "bmw", "subaru", "toyota"]

print("Car Names:")
for car in cars:
    if car == "bmw":
        print(car.upper())
    else:
        print(car.title())


# Checking for Equality (==)
car = "bmw"
print("\nChecking Equality:")
print(car == "bmw")

car = "audi"
print(car == "bmw")


# Ignoring Case While Comparing
car = "Audi"

print("\nIgnoring Case:")
print(car == "audi")          # Case-sensitive comparison
print(car.lower() == "audi")  # Case-insensitive comparison


# Checking for Inequality (!=)
requested_topping = "mushrooms"

print("\nChecking Inequality:")
if requested_topping != "anchovies":
    print("Hold the anchovies!")
    
# ============================================================
#          Checking Multiple Conditions in Python
# ============================================================
# The 'and' operator returns True only if both conditions are True.
# The 'or' operator returns True if at least one condition is True.


# Using the 'and' Operator
age_1 = 22
age_2 = 18

print("Using 'and' Operator:")
print(age_1 >= 21 and age_2 >= 21)

age_2 = 22
print(age_1 >= 21 and age_2 >= 21)


# Using the 'or' Operator
age_1 = 22
age_2 = 18

print("\nUsing 'or' Operator:")
print(age_1 >= 21 or age_2 >= 21)

age_1 = 18
print(age_1 >= 21 or age_2 >= 21)

# ============================================================
#          Checking Whether a Value Is in a List
# ============================================================
# The 'in' keyword is used to check whether a value exists in a list.

requested_toppings = ["mushrooms", "onions", "pineapple"]

print("Checking with 'in':")
print("mushrooms" in requested_toppings)
print("pepperoni" in requested_toppings)


# ============================================================
#       Checking Whether a Value Is Not in a List
# ============================================================
# The 'not in' keyword is used to check whether a value
# does not exist in a list.

banned_users = ["andrew", "carolina", "david"]
user = "marie"

print("\nChecking with 'not in':")

if user not in banned_users:
    print(f"{user.title()}, you can post a response.")

    
    
    
    
    
    
    
    
    
    
    
    