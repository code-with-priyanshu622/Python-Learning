# ============================================================
#                    Functions in Python
# ============================================================
# A function is a reusable block of code that performs
# a specific task. Functions help make programs organized,
# reusable, and easier to maintain.


# ============================================================
# 1. Defining a Function
# ============================================================

def python_user():
    """Display a welcome message."""
    print("Welcome to the Functions topic!")


# Calling the function
python_user()


# ============================================================
# 2. Passing Information to a Function
# ============================================================

def greet_user(username):
    """Display a personalized greeting."""
    print(f"Hello, {username.title()}!")


# Calling the function
greet_user("python student")


# ============================================================
# 3. Using a Function with a while Loop
# ============================================================
# This example repeatedly asks the user for their first
# and last name until they choose to quit.

def get_formatted_name(first_name, last_name):
    """Return a neatly formatted full name."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()


while True:
    print("\nPlease tell me your name:")
    print("(Enter 'q' at any time to quit)")

    f_name = input("First name: ")

    if f_name.lower() == "q":
        break

    l_name = input("Last name: ")

    if l_name.lower() == "q":
        break

    formatted_name = get_formatted_name(f_name, l_name)

    print(f"\nHello, {formatted_name}!")