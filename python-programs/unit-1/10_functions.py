"""
PyLearn - Unit I: Introduction to Python
Topic 10: Functions
Sub-points: Defining functions, Calling functions, Types of functions, *args and **kwargs
How to run: python 10_functions.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/functions).
"""

# Example 1: Defining, calling and returning
print("--- Example 1: Defining, calling and returning ---")
def gst_amount(price, rate):
    """Return the GST on a price for a given rate (%)."""
    return price * rate / 100

def show_price(item, price):
    print(f"{item}: Rs {price}")      # prints, returns None

tax = gst_amount(1200, 18)
print("GST on Rs 1200 at 18%:", tax)
print("Total:", 1200 + tax)

result = show_price("Headphones", 1499)
print("show_price returned:", result)
print(gst_amount.__doc__)

# Example 2: Default and keyword arguments
print("--- Example 2: Default and keyword arguments ---")
def ticket_fare(distance_km, rate_per_km=1.5, ac=False, discount=0):
    fare = distance_km * rate_per_km
    if ac:
        fare *= 2
    return round(fare - discount, 2)

print("Sleeper, 400 km:", ticket_fare(400))
print("AC, 400 km:", ticket_fare(400, ac=True))
print("Custom rate:", ticket_fare(400, 2))
print("Discounted AC:", ticket_fare(discount=100, distance_km=400, ac=True))

# Example 3: *args and **kwargs
print("--- Example 3: *args and **kwargs ---")
def average(*marks):
    """Average of any number of marks."""
    print("marks received as:", marks)
    return sum(marks) / len(marks) if marks else 0

def student_card(name, **details):
    print(f"Name: {name}")
    for key, value in details.items():
        print(f"  {key}: {value}")

print(average(70, 85, 90))
print(average(*[60, 75]))           # unpack a list into arguments
student_card("Meena", course="BCA", year=2, city="Chennai")

# Example 4: Scope, lambda and recursion
print("--- Example 4: Scope, lambda and recursion ---")
discount_rate = 10                    # global

def final_price(price):
    saving = price * discount_rate / 100   # local variable
    return price - saving

print("Final price:", final_price(800))

students = [("Asha", 88), ("Ravi", 95), ("Zoya", 79)]
print("By marks:", sorted(students, key=lambda s: s[1], reverse=True))

def factorial(n):
    if n <= 1:                        # base case
        return 1
    return n * factorial(n - 1)

print("5! =", factorial(5), "| 10! =", factorial(10))
