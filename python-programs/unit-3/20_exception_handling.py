"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 20: Exception handling
Sub-points: try-except-else, finally, except with no exception named, raise and custom exceptions
How to run: python 20_exception_handling.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/3/exception-handling).
"""

# Example 1: Catching specific exceptions
print("--- Example 1: Catching specific exceptions ---")
def to_marks(text):
    try:
        marks = int(text)
    except ValueError:
        return f"'{text}' is not a whole number"
    return f"Marks recorded: {marks}"

for entry in ["87", "ninety", "42.5", " 65 "]:
    print(to_marks(entry))

prices = {"chai": 10, "samosa": 15}
try:
    print(prices["dosa"])
except KeyError as err:
    print("No price for", err)

# Example 2: Safe division calculator
print("--- Example 2: Safe division calculator ---")
def safe_divide(a, b):
    try:
        result = float(a) / float(b)
    except ValueError:
        return "Error: please enter numbers only"
    except ZeroDivisionError:
        return "Error: cannot divide by zero"
    else:
        return f"{a} / {b} = {result:.2f}"
    finally:
        print(f"  (checked {a!r} and {b!r})")

for a, b in [("100", "8"), ("50", "0"), ("ten", "2"), ("7.5", "2.5")]:
    print(safe_divide(a, b))

# Example 3: Why a bare except is dangerous
print("--- Example 3: Why a bare except is dangerous ---")
def average_bad(marks):
    try:
        return sum(marks) / len(mark)      # typo: mark instead of marks
    except:                                # catches EVERYTHING
        return 0

def average_good(marks):
    try:
        return sum(marks) / len(marks)
    except ZeroDivisionError:              # only the case we expect
        return 0

print("Bad version:", average_bad([80, 90]))        # the typo is hidden!
print("Good version:", average_good([80, 90]))
print("Good version, empty list:", average_good([]))
try:
    average_good(None)
except Exception as err:
    print("Unexpected problem reported:", type(err).__name__, "-", err)

# Example 4: raise and a custom exception
print("--- Example 4: raise and a custom exception ---")
class InsufficientBalanceError(Exception):
    """Raised when a withdrawal is larger than the balance."""

def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise InsufficientBalanceError(f"Short by Rs {amount - balance}")
    return balance - amount

for amount in [500, 7000, -20]:
    try:
        left = withdraw(5000, amount)
        print(f"Withdrew Rs {amount}, balance Rs {left}")
    except InsufficientBalanceError as err:
        print("Declined:", err)
    except ValueError as err:
        print("Invalid:", err)
