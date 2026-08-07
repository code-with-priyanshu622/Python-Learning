# ============================================================
#                     Strings in Python
# ============================================================
# A string is a sequence of characters enclosed in single,
# double, or triple quotes.

message = 'I told my friend, "Python is my favorite language!"'
print(message)
print(type(message))


# String Case Methods
# Python provides built-in methods to change the case of a string.

name = "prince gangwar"

print(f"Title Case: {name.title()}")
print(f"Upper Case: {name.upper()}")
print(f"Lower Case: {name.lower()}")


# Formatted Strings (f-strings)
# f-strings allow variables to be inserted directly into a string.

first_name = "Prince"
last_name = "Gangwar"
full_name = f"{first_name} {last_name}"

print(f"Full Name: {full_name}")
print(f"Welcome, {full_name}!")


# Tabs and New Lines
# Escape characters are used to improve the formatting of output.

print("\nUsing Tab:")
print("\tPython")

print("\nUsing New Line:")
print("Students:\nSam\nJames\nJack")

print("\nUsing Tab and New Line Together:")
print("Languages:\n\tPython\n\tJava\n\tC++")


# Removing Extra Whitespace
# strip() removes spaces from both sides of a string.

favorite_language = "   Python   "

print(f"Original: '{favorite_language}'")
print(f"strip(): '{favorite_language.strip()}'")
print(f"lstrip(): '{favorite_language.lstrip()}'")
print(f"rstrip(): '{favorite_language.rstrip()}'")


# Removing a Prefix
# removeprefix() removes a specified prefix from a string.

website = "https://www.google.com"
print(f"Website: {website.removeprefix('https://')}")


# Quotes Inside Strings
# Use double quotes if the string contains a single quote.

message = "Hey, welcome to my code's repository!"
print(message)

# Incorrect Example:
# message = 'Hey, welcome to my code's repository!'
# This will raise a SyntaxError because the single quote
# before 's' ends the string.