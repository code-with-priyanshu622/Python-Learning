# ============================================================
#                     Calling Methods
# ============================================================

# A method is a function defined inside a class.
# We can call a method using the object and the dot (.) operator.


class Student:
    """Represent a student."""

    def __init__(self, name, section):
        self.name = name
        self.section = section

    def display_info(self):
        print(f"{self.name} is in section {self.section}.")


# Creating an object
student1 = Student("Raj", "A")

# Calling the method
student1.display_info()