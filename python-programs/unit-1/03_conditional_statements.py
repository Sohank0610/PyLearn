"""
PyLearn - Unit I: Introduction to Python
Topic 3: Conditional statements
Sub-points: if, if-else, if-elif-else, nested if-else, ternary, truthy/falsy
How to run: python 03_conditional_statements.py
"""

# Example 1: if-else
print("--- Example 1: if-else ---")
temperature = 38
if temperature > 35:
    print("It's hot, carry water")
else:
    print("Pleasant weather")

# Example 2: Grade calculator with elif
print("--- Example 2: Grades ---")
def grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"

for m in (95, 78, 61, 40, 12):
    print(m, "->", grade(m))

# Example 3: Nested if - train ticket concession
print("--- Example 3: Nested if ---")
def fare(age, is_student):
    base = 500
    if age >= 60:
        return base * 0.6
    else:
        if is_student:
            return base * 0.75
        else:
            return base

print(fare(65, False), fare(20, True), fare(30, False))

# Example 4: Ternary expression and truthy values
print("--- Example 4: Ternary ---")
n = 7
print("even" if n % 2 == 0 else "odd")
cart = []
print("Cart has items" if cart else "Cart is empty")
