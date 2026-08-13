# ============================================================
#                         Inheritance
# ============================================================

# Inheritance allows a child class to use the attributes
# and methods of a parent class.


# ============================================================
#                     Parent Class
# ============================================================

class Animal:
    """Represent a general animal."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

    def make_sound(self):
        print(f"{self.name} makes a sound.")


# ============================================================
#                      Child Class
# ============================================================

class Dog(Animal):
    """Represent a dog."""

    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def bark(self):
        print(f"{self.name} is barking.")

    # Method Overriding
    def make_sound(self):
        print(f"{self.name} says: Woof!")


# ============================================================
#                    Creating Objects
# ============================================================

dog1 = Dog("Bruno", 3, "Labrador")
dog2 = Dog("Rocky", 5, "German Shepherd")


# ============================================================
#                 Accessing Attributes
# ============================================================

print("Dog 1:")
print(f"Name: {dog1.name}")
print(f"Age: {dog1.age}")
print(f"Breed: {dog1.breed}")


# ============================================================
#                    Calling Methods
# ============================================================

dog1.eat()
dog1.sleep()
dog1.bark()
dog1.make_sound()


# ============================================================
#              Checking Inheritance
# ============================================================

print("\nInheritance Checks:")

print(isinstance(dog1, Dog))
print(isinstance(dog1, Animal))

print(issubclass(Dog, Animal))
print(issubclass(Animal, Dog))