"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 15: Interfaces and polymorphism
Sub-points: duck typing, abc.ABC + abstractmethod, overriding, operator overloading
How to run: python 15_interfaces_polymorphism.py
"""
from abc import ABC, abstractmethod
import math

# Example 1: Abstract base class as an interface
print("--- Example 1: Interface ---")
class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return round(math.pi * self.r ** 2, 2)

class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s * self.s

try:
    Shape()
except TypeError as e:
    print("Cannot create Shape:", type(e).__name__)

# Example 2: Polymorphism - same call, different behaviour
print("--- Example 2: Polymorphism ---")
for shape in (Circle(1), Square(3)):
    print(type(shape).__name__, shape.area())

# Example 3: Duck typing
print("--- Example 3: Duck typing ---")
class Duck:
    def speak(self): return "Quack"
class Robot:
    def speak(self): return "Beep boop"
for thing in (Duck(), Robot()):
    print(thing.speak())

# Example 4: Operator overloading
print("--- Example 4: Overloading ---")
class Wallet:
    def __init__(self, rupees): self.rupees = rupees
    def __add__(self, other): return Wallet(self.rupees + other.rupees)
    def __len__(self): return self.rupees
    def __repr__(self): return f"Wallet({self.rupees})"
print(Wallet(200) + Wallet(300), len(Wallet(50)))
