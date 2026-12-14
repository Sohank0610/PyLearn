"""
PyLearn - Unit I: Introduction to Python
Topic 4: Looping
Sub-points: for loop, while loop, nested loops, range()
How to run: python 04_looping.py
"""

# Example 1: for loop with range
print("--- Example 1: for + range ---")
for i in range(1, 6):
    print("Over", i)

# Example 2: Sum of marks with a for loop
print("--- Example 2: Sum of marks ---")
marks = [78, 85, 92, 66, 70]
total = 0
for m in marks:
    total += m
print("Total:", total)
print("Average:", total / len(marks))

# Example 3: while loop - savings goal
print("--- Example 3: while ---")
savings = 0
month = 0
while savings < 5000:
    savings += 1200
    month += 1
print(f"Goal reached in {month} months with Rs {savings}")

# Example 4: Nested loops - multiplication table
print("--- Example 4: Nested loops ---")
for i in range(1, 4):
    row = ""
    for j in range(1, 6):
        row += f"{i * j:4}"
    print(row)
