"""
PyLearn - Unit I: Introduction to Python
Topic 10: Functions
Sub-points: defining, calling, types of functions (built-in, user-defined, lambda, recursive), args
How to run: python 10_functions.py
"""

# Example 1: Define and call
print("--- Example 1: Define ---")
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ravi"))
print(greet("Sita", greeting="Namaste"))

# Example 2: *args and **kwargs
print("--- Example 2: args/kwargs ---")
def total(*nums):
    return sum(nums)

def profile(**info):
    return ", ".join(f"{k}={v}" for k, v in info.items())

print(total(10, 20, 30))
print(profile(name="Kiran", age=20))

# Example 3: Scope
print("--- Example 3: Scope ---")
count = 0
def increment():
    global count
    count += 1
increment()
increment()
print("count:", count)

# Example 4: Lambda and recursion
print("--- Example 4: Lambda + recursion ---")
square = lambda x: x * x
print(list(map(square, [1, 2, 3])))
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)
print("5! =", factorial(5))
