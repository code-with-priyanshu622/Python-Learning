# ============================================================
#                Arguments and Parameters in Python
# ============================================================
# Parameters are variables defined in a function.
# Arguments are the actual values passed to a function.


# ============================================================
# 1. Positional Arguments
# ============================================================
# Values are assigned to parameters based on their position.

def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet("hamster", "lucy")


# ============================================================
# 2. Keyword Arguments
# ============================================================
# Values are assigned using parameter names, so the order
# of arguments does not matter.

describe_pet(animal_type="hamster", pet_name="harry")


# ============================================================
# 3. Default Values
# ============================================================
# A default value is used if no argument is provided.

def describe_pet(pet_name, animal_type="dog"):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet("willie")


# ============================================================
# 4. Avoiding Argument Errors
# ============================================================
# If a required argument is missing, Python raises a TypeError.

def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

# This will raise an error because required arguments are missing.
# describe_pet()


# ============================================================
# 5. Making an Argument Optional
# ============================================================
# Giving a parameter a default value of an empty string ("")
# makes it optional.

def get_formatted_name(first_name, last_name, middle_name=""):
    """Return a neatly formatted full name."""

    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"

    return full_name.title()


# Function Call with Middle Name
musician = get_formatted_name("john", "hooker", "lee")
print(musician)

# Function Call without Middle Name
musician = get_formatted_name("john", "hooker")
print(musician)