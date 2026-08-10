# ============================================================
#                     Tuple in Python
# ============================================================
# A tuple is an ordered and immutable collection of items.
# It is created using parentheses () and cannot be modified
# after it is created.

# Creating a tuple
dimensions = (200, 50)

# Accessing tuple elements
print(f"Length: {dimensions[0]}")
print(f"Width: {dimensions[1]}")

# Tuples are immutable.
# The following line will raise a TypeError.
# dimensions[0] = 250


# Tuple with a single element
# A trailing comma is required to create a single-item tuple.
single_item = (3,)
print(f"Single Item Tuple: {single_item}")


# Looping through a tuple
print("\nOriginal Dimensions:")
for dimension in dimensions:
    print(dimension)


# Reassigning a tuple
# A tuple cannot be modified, but the variable can point to a new tuple.

dimensions = (400, 100)

print("\nUpdated Dimensions:")
for dimension in dimensions:
    print(dimension)


# Check the data type
print(f"\nData Type: {type(dimensions)}")