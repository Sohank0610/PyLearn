"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 11: Classes as user-defined data types
Sub-points: class syntax, attributes, methods, __init__, class vs instance attributes
How to run: python 11_classes_user_defined_types.py
"""

# Example 1: A class is a new data type
print("--- Example 1: BankAccount ---")
class BankAccount:
    bank_name = "PyLearn Bank"          # class attribute (shared)

    def __init__(self, owner, balance=0):
        self.owner = owner              # instance attributes
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient balance"
        self.balance -= amount
        return self.balance

acc = BankAccount("Riya", 1000)
print(acc.deposit(500))
print(acc.withdraw(2000))
print(acc.withdraw(300))
print(type(acc).__name__)

# Example 2: Class vs instance attributes
print("--- Example 2: Shared vs own ---")
a1 = BankAccount("A")
a2 = BankAccount("B")
print(a1.bank_name, a2.bank_name)
BankAccount.bank_name = "New Bank"
print(a1.bank_name, a2.bank_name)

# Example 3: Methods that use other methods
print("--- Example 3: Rectangle ---")
class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h
    def perimeter(self):
        return 2 * (self.w + self.h)
    def is_square(self):
        return self.w == self.h

r = Rectangle(4, 5)
print(r.area(), r.perimeter(), r.is_square())

# Example 4: Inspecting a class
print("--- Example 4: Inspect ---")
print([m for m in dir(Rectangle) if not m.startswith("_")])
print(vars(r))
