# ============================================================
#                  The Python Standard Library
# ============================================================

# Python comes with a large collection of built-in modules
# called the Python Standard Library.
#
# These modules provide ready-to-use functionality for
# common programming tasks.


# ============================================================
#                         math Module
# ============================================================

import math

number = 25

print("Square root:", math.sqrt(number))
print("Value of pi:", math.pi)


# ============================================================
#                       random Module
# ============================================================

import random

number = random.randint(1, 10)

print("Random number:", number)


# ============================================================
#                        datetime Module
# ============================================================

from datetime import datetime

current_time = datetime.now()

print("Current date and time:", current_time)