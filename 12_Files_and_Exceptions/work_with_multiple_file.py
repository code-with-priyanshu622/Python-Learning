# ============================================================
#              PART 3: WORKING WITH MULTIPLE FILES
# ============================================================

# We can work with multiple files using a list of file names.
# A loop can be used to open and read each file one by one.


# ============================================================
# 1. Creating a List of File Names
# ============================================================

file_names = ["python.txt", "numpy.txt", "pandas.txt"]


# ============================================================
# 2. Reading Multiple Files
# ============================================================

for file_name in file_names:

    print(f"\n--- Reading {file_name} ---")

    with open(file_name) as file:
        contents = file.read()

    print(contents)