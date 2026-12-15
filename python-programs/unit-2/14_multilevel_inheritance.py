"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 14: Multilevel inheritance
Sub-points: A to B to C chains, Method resolution order, super() through levels
How to run: python 14_multilevel_inheritance.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/2/multilevel-inheritance).
"""

# Example 1: Person -> Employee -> Manager
print("--- Example 1: Person -> Employee -> Manager ---")
class Person:
    def __init__(self, name):
        self.name = name
    def introduce(self):
        return f"Hi, I'm {self.name}"

class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary
    def pay_slip(self):
        return f"{self.name} earns Rs {self.salary:,} a month"

class Manager(Employee):
    def __init__(self, name, salary, team):
        super().__init__(name, salary)
        self.team = team
    def team_size(self):
        return f"{self.name} manages {len(self.team)} people"

m = Manager("Meera", 120000, ["Asha", "Ravi", "Kabir"])
print(m.introduce())      # from Person
print(m.pay_slip())       # from Employee
print(m.team_size())      # Manager's own

# Example 2: Inspecting the MRO
print("--- Example 2: Inspecting the MRO ---")
class Person:
    def role(self):
        return "person"

class Employee(Person):
    def role(self):
        return "employee"

class Manager(Employee):
    pass

print("MRO:", [cls.__name__ for cls in Manager.__mro__])
m = Manager()
print("m.role() ->", m.role())
print("Defined in:", next(c.__name__ for c in Manager.__mro__ if "role" in c.__dict__))
print("Manager is a Person?", isinstance(m, Person))

# Example 3: super() through every level
print("--- Example 3: super() through every level ---")
class Person:
    def __init__(self, name):
        print("  Person.__init__")
        self.name = name
    def describe(self):
        return self.name

class Employee(Person):
    def __init__(self, name, dept):
        print("  Employee.__init__")
        super().__init__(name)
        self.dept = dept
    def describe(self):
        return f"{super().describe()} | {self.dept}"

class Manager(Employee):
    def __init__(self, name, dept, reports):
        print("  Manager.__init__")
        super().__init__(name, dept)
        self.reports = reports
    def describe(self):
        return f"{super().describe()} | {self.reports} reports"

print("Creating:")
boss = Manager("Arjun", "Sales", 8)
print(boss.describe())

# Example 4: Multilevel vs multiple inheritance
print("--- Example 4: Multilevel vs multiple inheritance ---")
class Animal:
    def move(self):
        return "moves"

class Bird(Animal):                 # multilevel: Animal -> Bird -> Parrot
    def move(self):
        return "flies"

class Parrot(Bird):
    pass

class Swimmer:
    def move(self):
        return "swims"

class Duck(Bird, Swimmer):          # multiple: two parents
    pass

print("Parrot:", Parrot().move(), [c.__name__ for c in Parrot.__mro__])
print("Duck:  ", Duck().move(), [c.__name__ for c in Duck.__mro__])
