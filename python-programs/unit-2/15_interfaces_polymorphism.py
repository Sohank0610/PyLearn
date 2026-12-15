"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 15: Interfaces and polymorphism
Sub-points: Abstract base classes, Duck typing, Operator overloading
How to run: python 15_interfaces_polymorphism.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/2/interfaces-polymorphism).
"""

# Example 1: Duck typing: no common parent needed
print("--- Example 1: Duck typing: no common parent needed ---")
class UPI:
    def pay(self, amount):
        return f"Paid Rs {amount} via UPI"

class Card:
    def pay(self, amount):
        return f"Paid Rs {amount} by card (2% fee: Rs {amount * 0.02:.2f})"

class Cash:
    def pay(self, amount):
        return f"Collected Rs {amount} in cash"

def checkout(method, amount):
    return method.pay(amount)        # works with anything that has pay()

for m in [UPI(), Card(), Cash()]:
    print(checkout(m, 450))

# Example 2: Abstract base class as an interface
print("--- Example 2: Abstract base class as an interface ---")
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

    def describe(self):
        return f"{type(self).__name__} with area {self.area()}"

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side ** 2

class Incomplete(Shape):
    pass                              # forgot area()

print(Square(4).describe())
for cls in (Shape, Incomplete):
    try:
        cls()
    except TypeError as err:
        print("TypeError:", err)

# Example 3: Polymorphism with Shape.area()
print("--- Example 3: Polymorphism with Shape.area() ---")
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return round(3.14159 * self.r ** 2, 2)

class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

class Triangle(Shape):
    def __init__(self, b, h): self.b, self.h = b, h
    def area(self): return 0.5 * self.b * self.h

shapes = [Circle(3), Rectangle(4, 5), Triangle(6, 2)]
for s in shapes:
    print(f"{type(s).__name__:<10} area = {s.area()}")
print("Total area:", round(sum(s.area() for s in shapes), 2))

# Example 4: Operator overloading: + and len()
print("--- Example 4: Operator overloading: + and len() ---")
class Money:
    def __init__(self, rupees):
        self.rupees = rupees
    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.rupees + other.rupees)
    def __str__(self):
        return f"Rs {self.rupees:,}"

class Cart:
    def __init__(self):
        self.items = []
    def add(self, name, price):
        self.items.append((name, Money(price)))
    def __len__(self):
        return len(self.items)

cart = Cart()
cart.add("Kurta", 1299)
cart.add("Dupatta", 499)
total = cart.items[0][1] + cart.items[1][1]
print("Items:", len(cart), "| Total:", total)
