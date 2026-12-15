"""
PyLearn - Unit I: Introduction to Python
Topic 4: Looping
Sub-points: for loop, while loop, nested loops, range()
How to run: python 04_looping.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/looping).
"""

# Example 1: Sum of marks
print("--- Example 1: Sum of marks ---")
marks = [78, 92, 65, 88, 71]
total = 0

for mark in marks:
    total = total + mark
    print("Added", mark, "-> total so far:", total)

average = total / len(marks)
print("Total:", total)
print("Average:", round(average, 2))

# Example 2: Multiplication table with range()
print("--- Example 2: Multiplication table with range() ---")
n = 7
print(f"Table of {n}")
total = 0
for i in range(1, 11):
    print(f"{n} x {i:>2} = {n * i:>3}")
    total += n * i
print("Sum of the table:", total)

# Example 3: Guess the number (uses input)
print("--- Example 3: Guess the number (uses input) ---")
# This demo reads its input() values from a list so it runs without typing.
# Delete these lines to type your own values instead.
_demo_inputs = iter(['7', '3', '5'])


def input(prompt=""):
    value = next(_demo_inputs)
    print(f"{prompt}{value}")
    return value

secret = 5
attempts = 0
guess = 0

while guess != secret:
    guess = int(input("Your guess (1-9): "))
    attempts += 1
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")

print(f"Correct! You took {attempts} attempts.")
del input  # back to the real input()

# Example 4: Star pyramid with nested loops
print("--- Example 4: Star pyramid with nested loops ---")
rows = 5
for i in range(1, rows + 1):
    spaces = " " * (rows - i)
    stars = ""
    for j in range(i):
        stars += "* "
    print(spaces + stars.rstrip())
