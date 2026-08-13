# ============================================================
#                     The __init__() Method
# ============================================================

# The __init__() method is a special method in Python.
# It is automatically called when an object is created.
# It is mainly used to initialize the object's attributes.


class Student:
    """Represent a student."""

    def __init__(self, name, section):
        self.name = name
        self.section = section


# Creating an object of the Student class
student1 = Student("Raj", "A")

# Accessing the object's attributes
print(student1.name)
print(student1.section)

# ============================================================
#                  Accessing Attributes
# ============================================================

# Attributes are variables that belong to an object.
# We can access an object's attributes using the dot (.)
# operator.


class Student:
    """Represent a student."""

    def __init__(self, name, section):
        self.name = name
        self.section = section


# Creating an object
student1 = Student("Raj", "A")

# Accessing the object's attributes
print(student1.name)
print(student1.section)