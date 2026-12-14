"""
PyLearn - Unit I: Introduction to Python
Topic 2: Variables, data types, operators
Sub-points: int/float/complex/str/bool/None, type(), casting, arithmetic, comparison, logical, membership, identity
How to run: python 02_variables_datatypes_operators.py
"""

# Example 1: Data types
print("--- Example 1: Data types ---")
age = 19
price = 49.99
z = 2 + 3j
name = "Priya"
is_student = True
nothing = None
for value in (age, price, z, name, is_student, nothing):
    print(repr(value), "->", type(value).__name__)

# Example 2: Arithmetic operators
print("--- Example 2: Arithmetic ---")
a, b = 17, 5
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** 2 =", a ** 2)

# Example 3: Casting
print("--- Example 3: Casting ---")
print(int("42") + 8)
print(float("3.5") * 2)
print(str(100) + " rupees")
print(bool(0), bool(""), bool("hi"))

# Example 4: Comparison, logical, membership, identity
print("--- Example 4: More operators ---")
score = 85
print(score > 80 and score < 90)
print(not score == 85)
print("a" in "Python", "y" in "Python")
x = [1, 2]
y = x
w = [1, 2]
print(x is y, x is w, x == w)
print("Precedence 2 + 3 * 4 =", 2 + 3 * 4)
