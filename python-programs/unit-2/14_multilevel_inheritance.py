"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 14: Multilevel inheritance
Sub-points: A -> B -> C chain, MRO, super() through levels
How to run: python 14_multilevel_inheritance.py
"""

class Person:
    def __init__(self, name):
        self.name = name
    def intro(self):
        return f"I am {self.name}"

class Employee(Person):
    def __init__(self, name, emp_id):
        super().__init__(name)
        self.emp_id = emp_id
    def intro(self):
        return super().intro() + f", employee #{self.emp_id}"

class Manager(Employee):
    def __init__(self, name, emp_id, team):
        super().__init__(name, emp_id)
        self.team = team
    def intro(self):
        return super().intro() + f", managing {len(self.team)} people"

# Example 1: Chain of constructors
print("--- Example 1: Chain ---")
m = Manager("Kavya", 101, ["A", "B", "C"])
print(m.name, m.emp_id, m.team)

# Example 2: super() through levels
print("--- Example 2: intro ---")
print(m.intro())

# Example 3: Method Resolution Order
print("--- Example 3: MRO ---")
print([c.__name__ for c in Manager.__mro__])

# Example 4: isinstance across levels
print("--- Example 4: isinstance ---")
print(isinstance(m, Person), isinstance(m, Employee), isinstance(Person("x"), Manager))
