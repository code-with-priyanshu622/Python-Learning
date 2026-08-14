# ============================================================
#                     PART 4: EXCEPTIONS
# ============================================================

# Exceptions are errors that occur while a program is running.
# We can handle exceptions using try and except so that
# our program does not crash unexpectedly.


# ============================================================
# 1. What is an Exception?
# ============================================================

# An exception occurs when Python encounters an unexpected
# situation while running the program.


# ============================================================
# 2. ZeroDivisionError
# ============================================================

print("\n--- ZeroDivisionError ---")

try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("You cannot divide a number by zero.")


# ============================================================
# 3. FileNotFoundError
# ============================================================

print("\n--- FileNotFoundError ---")

try:
    with open("unknown_file.txt") as file:
        contents = file.read()

    print(contents)

except FileNotFoundError:
    print("The file was not found.")


# ============================================================
# 4. try-except
# ============================================================

print("\n--- try-except ---")

try:
    number = int(input("Enter a number: "))
    print(f"You entered: {number}")

except ValueError:
    print("Please enter a valid number.")


# ============================================================
# 5. Handling ValueError
# ============================================================

print("\n--- ValueError ---")

try:
    age = int(input("Enter your age: "))
    print(f"Your age is {age}.")

except ValueError:
    print("Please enter your age as a number.")


# ============================================================
# 6. Using else
# ============================================================

print("\n--- try-except-else ---")

try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input.")

else:
    print(f"You entered {number} successfully.")


# ============================================================
# 7. Using finally
# ============================================================

print("\n--- try-except-finally ---")

try:
    number = int(input("Enter a number: "))
    print(f"You entered {number}.")

except ValueError:
    print("Invalid input.")

finally:
    print("This block always runs.")


# ============================================================
# 8. Preventing Program Crashes
# ============================================================

print("\n--- Preventing Program Crashes ---")

while True:
    try:
        number = int(input("Enter a number: "))
        break

    except ValueError:
        print("Invalid input. Please try again.")

print(f"You entered: {number}")


# ============================================================
# 9. Using pass
# ============================================================

print("\n--- Using pass ---")

try:
    with open("optional_file.txt") as file:
        contents = file.read()

except FileNotFoundError:
    pass

print("Program continues running.")
