"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 20: Exception handling
Sub-points: try-except, multiple except, else, finally, except with no exception named, raise, custom exceptions
How to run: python 20_exception_handling.py
"""

# Example 1: try-except-else-finally
print("--- Example 1: try/except/else/finally ---")
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    else:
        print("Division OK")
        return result
    finally:
        print("finally always runs")

print(divide(10, 2))
print(divide(1, 0))

# Example 2: Multiple except blocks
print("--- Example 2: multiple except ---")
for raw in ("42", "abc", None):
    try:
        print(int(raw) * 2)
    except ValueError:
        print(f"{raw!r} is not a number")
    except TypeError:
        print("Got None, expected text")

# Example 3: except with no exception named (catches everything - use sparingly)
print("--- Example 3: bare except ---")
try:
    [1, 2, 3][10]
except:   # noqa: E722  - catches ALL errors, even ones you didn't expect
    print("Something went wrong (bare except hides the real error type)")

# Example 4: raise and custom exceptions
print("--- Example 4: custom exception ---")
class InsufficientBalance(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalance(f"Need Rs {amount - balance} more")
    return balance - amount

try:
    withdraw(500, 800)
except InsufficientBalance as e:
    print("Error:", e)
