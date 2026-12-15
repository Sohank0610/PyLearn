"""
PyLearn - Unit I: Introduction to Python
Topic 2: Variables, data types, operators
Sub-points: Variables, Data types, Type casting, Operators
How to run: python 02_variables_datatypes_operators.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/variables-datatypes-operators).
"""

# Example 1: Shopping bill with variables
print("--- Example 1: Shopping bill with variables ---")
item = "Cricket bat"
price = 1299.0          # float: rupees
quantity = 2            # int
in_stock = True         # bool
coupon = None           # no coupon yet

subtotal = price * quantity
print("Item:", item)
print("Subtotal:", subtotal)
print("Types:", type(price).__name__, type(quantity).__name__, type(in_stock).__name__)
print("Coupon applied?", coupon is not None)

# Example 2: Type casting text to numbers
print("--- Example 2: Type casting text to numbers ---")
marks_text = "87"          # input() would give text like this
fees_text = "15499.50"

marks = int(marks_text)
fees = float(fees_text)
print(marks + 10)                  # maths works now
print(fees * 2)
print(int(9.99), round(9.99))      # truncate vs round
print(str(marks) + " out of 100")  # back to text to join
print(bool(0), bool(""), bool("0"), bool(42))

# Example 3: Floor division and modulus: splitting things up
print("--- Example 3: Floor division and modulus: splitting things up ---")
total_minutes = 135
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{total_minutes} minutes = {hours} h {minutes} min")

amount = 2870
notes_500 = amount // 500
remaining = amount % 500
print(f"Rs {amount} = {notes_500} notes of 500 + Rs {remaining}")

for n in [14, 7]:
    print(n, "is even?", n % 2 == 0)
print("2 to the power 10 =", 2 ** 10)

# Example 4: Comparison, logic, membership and identity
print("--- Example 4: Comparison, logic, membership and identity ---")
age = 20
has_ticket = True
print("Can enter:", age >= 18 and has_ticket)
print("Teen:", 13 <= age <= 19)

snack = "samosa"
print("'sam' in snack:", "sam" in snack)
print("pizza not in menu:", "pizza" not in ["idli", "dosa", "vada"])

list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a
print("a == b:", list_a == list_b, "| a is b:", list_a is list_b)
print("a is c:", list_a is list_c)
print("6 & 3 =", 6 & 3, "| 2 + 3 * 4 =", 2 + 3 * 4)
