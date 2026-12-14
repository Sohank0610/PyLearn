"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 13: Single inheritance
Sub-points: parent/child, super().__init__, method overriding, issubclass
How to run: python 13_single_inheritance.py
"""

class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

    def describe(self):
        return f"{self.brand} with {self.wheels} wheels"

    def horn(self):
        return "Beep"

class Car(Vehicle):
    def __init__(self, brand, seats):
        super().__init__(brand, 4)
        self.seats = seats

    def describe(self):                       # overriding
        return super().describe() + f" and {self.seats} seats"

# Example 1: Child reuses parent code
print("--- Example 1: Reuse ---")
car = Car("Tata", 5)
print(car.horn())

# Example 2: Overriding
print("--- Example 2: Override ---")
print(Vehicle("Hero", 2).describe())
print(car.describe())

# Example 3: issubclass / isinstance
print("--- Example 3: Checks ---")
print(issubclass(Car, Vehicle), isinstance(car, Vehicle))

# Example 4: Employee -> Developer
print("--- Example 4: Salary ---")
class Employee:
    def __init__(self, name, salary):
        self.name, self.salary = name, salary
    def annual(self):
        return self.salary * 12

class Developer(Employee):
    def annual(self):
        return super().annual() + 50000   # bonus

print(Employee("Asha", 40000).annual())
print(Developer("Dev", 40000).annual())
