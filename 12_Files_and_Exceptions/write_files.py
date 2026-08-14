# ============================================================
#                  PART 2: WRITING TO A FILE
# ============================================================


# ============================================================
# 1. Writing to an Empty File
# ============================================================

# The "w" mode is used to write data to a file.
# If the file does not exist, Python creates it.
# If the file already exists, its old content is replaced.

with open("notes.txt", "w") as file:
    file.write("I am learning Python.")

print("Data written to the file successfully.")


# ============================================================
# 2. Writing Multiple Lines
# ============================================================

# The "\n" character is used to start a new line.

with open("notes.txt", "w") as file:
    file.write("Python\n")
    file.write("NumPy\n")
    file.write("Pandas\n")
    file.write("Matplotlib\n")

print("Multiple lines written successfully.")


# ============================================================
# 3. Appending to a File
# ============================================================

# The "a" mode adds new content to the end of the file.
# Existing content is not deleted.

with open("notes.txt", "a") as file:
    file.write("Scikit-learn\n")
    file.write("Machine Learning\n")

print("New content appended successfully.")


# ============================================================
# 4. Reading the Final File
# ============================================================

# Open the file in read mode to check the final content.

with open("notes.txt", "r") as file:
    contents = file.read()

print("\nFinal File Content:")
print(contents)