# ============================================================
#          Setting a Default Value for an Attribute
# ============================================================

# We can assign a default value to an attribute.
# If no value is provided, Python uses the default value.


class Mobile:
    """Represent a mobile phone."""

    def __init__(self, brand, storage=128):
        self.brand = brand
        self.storage = storage

    def display_info(self):
        print(f"{self.brand} mobile has {self.storage} GB storage.")


# Creating objects
mobile1 = Mobile("Samsung")
mobile2 = Mobile("Apple", 256)

# Calling the method
mobile1.display_info()
mobile2.display_info()

# ============================================================
#          Modifying an Attribute's Value Directly
# ============================================================

# We can change the value of an attribute directly
# by using the object name and the dot (.) operator.


class BankAccount:
    """Represent a bank account."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def display_balance(self):
        print(f"{self.owner}'s balance is ₹{self.balance}.")


# Creating an object
account1 = BankAccount("Raj", 5000)

# Displaying the original balance
account1.display_balance()

# Modifying the balance directly
account1.balance = 7500

# Displaying the updated balance
account1.display_balance()

# ============================================================
#       Modifying an Attribute's Value Through a Method
# ============================================================

# We can modify an attribute's value by using a method.
# The method updates the attribute through self.


class BankAccount:
    """Represent a bank account."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def update_balance(self, new_balance):
        self.balance = new_balance

    def display_balance(self):
        print(f"{self.owner}'s balance is ₹{self.balance}.")


# Creating an object
account1 = BankAccount("Raj", 5000)

# Displaying the original balance
account1.display_balance()

# Modifying the balance through a method
account1.update_balance(7500)

# Displaying the updated balance
account1.display_balance()