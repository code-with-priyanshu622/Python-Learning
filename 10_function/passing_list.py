# ============================================================
# 5. Passing a List
# ============================================================
# You can pass an entire list to a function. The function
# can then work with each item in the list.

def greet_users(names):
    """Display a simple greeting to each user."""

    for name in names:
        message = f"Hello, {name.title()}!"
        print(message)


# List of users
usernames = ["hannah", "ty", "margot"]

# Passing the list to the function
greet_users(usernames)

# ============================================================
# 6. Modifying a List in a Function
# ============================================================
# A function can modify a list that is passed to it.
# In this example, unprinted designs are moved to the
# completed models list.

def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design until none are left.
    Move each completed design to completed_models.
    """

    while unprinted_designs:
        current_design = unprinted_designs.pop()

        print(f"Printing model: {current_design}")

        completed_models.append(current_design)


def show_completed_models(completed_models):
    """Display all completed models."""

    print("\nThe following models have been printed:")

    for completed_model in completed_models:
        print(completed_model)


# List of designs that need to be printed
unprinted_designs = [
    "phone case",
    "robot pendant",
    "dodecahedron",
]

# Empty list for completed models
completed_models = []

# Function Calls
print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)

# ============================================================
# 7. Preventing a Function from Modifying a List
# ============================================================
# Pass a copy of the list (list[:]) if you want to keep the
# original list unchanged.

def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design until none are left.
    Move each completed design to completed_models.
    """

    while unprinted_designs:
        current_design = unprinted_designs.pop()

        print(f"Printing model: {current_design}")

        completed_models.append(current_design)


def show_completed_models(completed_models):
    """Display all completed models."""

    print("\nThe following models have been printed:")

    for completed_model in completed_models:
        print(completed_model)


# Original list of designs
unprinted_designs = [
    "phone case",
    "robot pendant",
    "dodecahedron",
]

completed_models = []

# Pass a COPY of the list to prevent modifying the original
print_models(unprinted_designs[:], completed_models)

show_completed_models(completed_models)

print("\nOriginal unprinted designs:")
print(unprinted_designs)

# Passing an Arbitrary Number of Arguments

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