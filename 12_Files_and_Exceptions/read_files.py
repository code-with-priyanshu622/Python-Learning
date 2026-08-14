# ============================================================
#                     PART 1: FILES
# ============================================================

# ============================================================
# 1. Reading from a File
# ============================================================

with open("learning.txt") as file:
    contents = file.read()

print("Contents of learning.txt:")
print(contents)


# ============================================================
# 2. Reading the Contents of a File
# ============================================================

with open("learning.txt") as file:
    contents = file.read()

print("\nFull File Content:")
print(contents)


# ============================================================
# 3. Reading a File Line by Line
# ============================================================

print("\nReading File Line by Line:")

with open("learning.txt") as file:
    for line in file:
        print(line.strip())


# ============================================================
# 4. Making a List of Lines
# ============================================================

with open("learning.txt") as file:
    lines = file.readlines()

print("\nList of Lines:")
print(lines)


# ============================================================
# 5. Working with a File's Contents
# ============================================================

with open("learning.txt") as file:
    contents = file.read()

words = contents.split()

print("\nWorking with File Contents:")
print("Total words:", len(words))


# ============================================================
# 6. Working with Large Files
# ============================================================

print("\nReading a Large File Line by Line:")

with open("digits.txt") as file:
    for line in file:
        print(line.strip())


# ============================================================
# 7. Is Your Birthday Contained in Pi?
# ============================================================

with open("pi_digits.txt") as file:
    pi = file.read()

birthday = "21022005"

print("\nChecking Birthday in Pi:")

if birthday in pi:
    print("Your birthday appears in the digits of pi.")
else:
    print("Your birthday does not appear in the digits of pi.")


# ============================================================
# 8. Reading Multiple Files
# ============================================================

file_names = ["python.txt", "numpy.txt", "pandas.txt"]

print("\nReading Multiple Files:")

for file_name in file_names:
    print(f"\n--- {file_name} ---")

    with open(file_name) as file:
        contents = file.read()

    print(contents)