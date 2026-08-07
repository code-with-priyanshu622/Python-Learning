# ============================================================
#               String Slicing in Python
# ============================================================
# Slicing is used to extract a part (substring) of a string.
#
# Syntax:
# string[start : end : step]
#
# start -> Starting index (included)
# end   -> Ending index (excluded)
# step  -> Number of characters to skip (optional)

language = "Python"

print(language[0:2])   # Py
print(language[0:4])   # Pyth
print(language[2:5])   # tho
print(language[:3])    # Pyt
print(language[3:])    # hon
print(language[:])     # Python

