# ============================================================
#                    While Loops in Python
# ============================================================
# A while loop runs as long as its condition remains True.
# Unlike a for loop, which iterates over a collection,
# a while loop continues until a specific condition becomes False.


# ============================================================
# 1. The while Loop in Action
# ============================================================

current_number = 1

while current_number <= 7:
    print(current_number)
    current_number += 1


# ============================================================
# 2. Letting the User Choose When to Quit
# ============================================================

data = "\nTell me your name and your course:"
data += "\nEnter 'quit' to end the program: "

message = ""

while message != "quit":
    message = input(data)

    if message != "quit":
        print(f"You entered: {message}")


# ============================================================
# 3. Using a Flag
# ============================================================
# A flag is a Boolean variable (True/False) used to control
# the flow of a program.

data = "\nTell me your name and your course:"
data += "\nEnter 'quit' to end the program: "

active = True

while active:
    message = input(data)

    if message == "quit":
        active = False
    else:
        print(f"You entered: {message}")


# ============================================================
# 4. Using break to Exit a Loop
# ============================================================

secret_number = 7

while True:
    guess = int(input("Guess the number: "))

    if guess == secret_number:
        print("Correct! You guessed it.")
        break

    print("Wrong guess, try again.")


# ============================================================
# 5. Using continue in a Loop
# ============================================================

current_number = 0

while current_number < 10:
    current_number += 1

    if current_number == 5:
        continue

    print(current_number)


# ============================================================
# 6. Avoiding Infinite Loops
# ============================================================

x = 1

while x <= 5:
    print(x)
    x += 1

# If you remove "x += 1", the loop will never end.


# ============================================================
# 7. Moving Items from One List to Another
# ============================================================

# Start with users that need to be verified.
unconfirmed_users = ["alice", "brian", "candace"]
confirmed_users = []

# Verify each user until there are no unconfirmed users left.
while unconfirmed_users:
    current_user = unconfirmed_users.pop()

    print(f"Verifying user: {current_user.title()}")

    confirmed_users.append(current_user)

print("\nThe following users have been confirmed:")

for confirmed_user in confirmed_users:
    print(confirmed_user.title())


# ============================================================
# 8. Removing All Instances of Specific Values from a List
# ============================================================

pets = ["dog", "cat", "dog", "goldfish", "cat", "rabbit", "cat"]

print("\nOriginal List:")
print(pets)

while "cat" in pets:
    pets.remove("cat")

print("\nUpdated List:")
print(pets)


# ============================================================
# 9. Filling a Dictionary with User Input
# ============================================================

responses = {}

polling_active = True

while polling_active:

    name = input("\nWhat is your name? ")

    response = input(
        "Which mountain would you like to climb someday? "
    )

    responses[name] = response

    repeat = input(
        "Would you like another person to respond? (yes/no): "
    )

    if repeat.lower() == "no":
        polling_active = False


print("\n----- Poll Results -----")

for name, response in responses.items():
    print(f"{name.title()} would like to climb {response.title()}.")