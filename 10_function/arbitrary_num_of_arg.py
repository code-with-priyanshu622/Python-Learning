# ============================================================
# 8. Passing an Arbitrary Number of Arguments
# ============================================================
# Use *args to allow a function to accept any number of
# positional arguments.

def make_pizza(*toppings):
    """
    Print the list of toppings requested for a pizza.
    """

    print("\nMaking a pizza with the following toppings:")

    for topping in toppings:
        print(f"- {topping}")


# Function Calls
make_pizza("pepperoni")
make_pizza("mushrooms", "green peppers", "extra cheese")

# ============================================================
# 9. Using Arbitrary Keyword Arguments
# ============================================================
# Use **kwargs to allow a function to accept any number of
# keyword arguments.

def build_profile(first, last, **user_info):
    """
    Build a dictionary containing everything we know
    about a user.
    """

    user_info["first_name"] = first
    user_info["last_name"] = last

    return user_info


# Function Call
user_profile = build_profile(
    "albert",
    "einstein",
    location="princeton",
    field="physics",
)

print(user_profile)
















# ============================================================
# 8. Mixing Positional and Arbitrary Arguments
# ============================================================
# You can combine positional arguments with arbitrary
# arguments (*args). Positional arguments must always
# come before *args.

def make_pizza(size, *toppings):
    """
    Summarize the pizza we are about to make.
    """
    print(f"\nMaking a {size}-inch pizza with the following toppings:")

    for topping in toppings:
        print(f"- {topping}")


# Function Calls
make_pizza(12, "pepperoni")
make_pizza(16, "mushrooms", "green peppers", "extra cheese")