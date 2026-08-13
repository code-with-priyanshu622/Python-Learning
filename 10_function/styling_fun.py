# ============================================================
# 11. Styling Functions
# ============================================================
# Follow Python's PEP 8 style guide when writing functions.

def describe_pet(animal_type, pet_name):
    """
    Display information about a pet.

    Parameters:
        animal_type (str): The type of the pet.
        pet_name (str): The name of the pet.
    """

    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


# Function Call
describe_pet("dog", "buddy")