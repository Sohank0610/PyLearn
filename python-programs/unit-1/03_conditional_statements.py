"""
PyLearn - Unit I: Introduction to Python
Topic 3: Conditional statements
Sub-points: if, if-else, nested if-else, elif
How to run: python 03_conditional_statements.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/conditional-statements).
"""

# Example 1: Free delivery check
print("--- Example 1: Free delivery check ---")
order_total = 640
delivery = 40

if order_total >= 500:
    delivery = 0
    print("Yay! Free delivery unlocked.")

print("Order total:", order_total)
print("Delivery charge:", delivery)
print("Amount to pay:", order_total + delivery)

# Example 2: Marks to grade with elif
print("--- Example 2: Marks to grade with elif ---")
def grade(marks):
    if marks >= 90:
        return "O (Outstanding)"
    elif marks >= 75:
        return "A (Very good)"
    elif marks >= 60:
        return "B (Good)"
    elif marks >= 35:
        return "P (Pass)"
    else:
        return "F (Fail)"

for m in [96, 81, 64, 35, 22]:
    print(m, "->", grade(m))

# Example 3: Train ticket price with nested if
print("--- Example 3: Train ticket price with nested if ---")
def ticket_price(age, is_student):
    base = 500
    if age < 5:
        return 0                      # infants travel free
    else:
        if age >= 60:
            return base * 60 // 100   # 40% senior discount
        elif is_student:
            return base * 75 // 100   # 25% student discount
        else:
            return base

print("Age 3:", ticket_price(3, False))
print("Age 65:", ticket_price(65, False))
print("Age 19 student:", ticket_price(19, True))
print("Age 30:", ticket_price(30, False))

# Example 4: Ternary expression and truthy values
print("--- Example 4: Ternary expression and truthy values ---")
marks = 48
result = "Pass" if marks >= 35 else "Fail"
print("Result:", result)

for n in [7, 12]:
    kind = "even" if n % 2 == 0 else "odd"
    print(n, "is", kind)

username = ""
cart = ["notebook", "pen"]
print("Hello,", username if username else "Guest")
if cart:
    print("Items in cart:", len(cart))
