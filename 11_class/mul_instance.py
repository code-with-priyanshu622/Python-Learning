# ============================================================
#                 Creating Multiple Instances
# ============================================================

# A class can be used to create multiple objects.
# Each object is a separate instance of the class.


class Car:
    """Represent a car."""

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def display_info(self):
        print(f"This is a {self.color} {self.brand}.")


# Creating multiple instances of the Car class
car1 = Car("Toyota", "White")
car2 = Car("Honda", "Black")
car3 = Car("BMW", "Blue")


# Calling the method for each object
car1.display_info()
car2.display_info()
car3.display_info()

# ============================================================
#            Working with Classes and Instances
# ============================================================

# A class defines the blueprint.
# Instances (objects) use that blueprint with their own data.


class Laptop:
    """Represent a laptop."""

    def __init__(self, brand, ram):
        self.brand = brand
        self.ram = ram

    def show_specs(self):
        print(f"{self.brand} laptop has {self.ram} GB RAM.")


# Creating instances
laptop1 = Laptop("Dell", 8)
laptop2 = Laptop("HP", 16)

# Working with instances
laptop1.show_specs()
laptop2.show_specs()

# Updating an instance attribute
laptop1.ram = 12

print("\nAfter RAM Upgrade:")
laptop1.show_specs()