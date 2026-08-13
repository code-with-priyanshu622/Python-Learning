# ============================================================
# 4. Return Values
# ============================================================
# A function can return a value using the 'return' statement.


# ============================================================
# Returning a Simple Value
# ============================================================

def get_formatted_name(first_name, last_name):
    """Return a neatly formatted full name."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()


# Function Call
musician = get_formatted_name("jimi", "hendrix")
print(musician)


# ============================================================
# Returning a Dictionary
# ============================================================
# A function can also return a dictionary containing
# multiple pieces of related information.

def build_person(first_name, last_name):
    """Return a dictionary containing information about a person."""

    person = {
        "first": first_name,
        "last": last_name,
    }

    return person


# Function Call
musician = build_person("jimi", "hendrix")
print(musician)