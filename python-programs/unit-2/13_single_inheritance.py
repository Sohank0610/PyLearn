"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 13: Single inheritance
Sub-points: Parent and child classes, super(), Method overriding
How to run: python 13_single_inheritance.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/2/single-inheritance).
"""

# Example 1: Child inherits from parent
print("--- Example 1: Child inherits from parent ---")
class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

    def describe(self):
        return f"{self.brand} with {self.wheels} wheels"

    def start(self):
        return f"{self.brand} engine started"

class Car(Vehicle):
    def honk(self):
        return "Beep beep!"

my_car = Car("Maruti", 4)
print(my_car.describe())     # inherited
print(my_car.start())        # inherited
print(my_car.honk())         # Car's own method

# Example 2: super().__init__ to extend setup
print("--- Example 2: super().__init__ to extend setup ---")
class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

class Car(Vehicle):
    def __init__(self, brand, seats, fuel="petrol"):
        super().__init__(brand, 4)       # parent sets brand, wheels
        self.seats = seats               # child's extra data
        self.fuel = fuel

nexon = Car("Tata Nexon", 5, fuel="electric")
print(nexon.brand, nexon.wheels, nexon.seats, nexon.fuel)
print(vars(nexon))

# Example 3: Method overriding with super()
print("--- Example 3: Method overriding with super() ---")
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def describe(self):
        return f"{self.brand}"

    def toll(self):
        return 50

class Truck(Vehicle):
    def __init__(self, brand, load_tonnes):
        super().__init__(brand)
        self.load = load_tonnes

    def describe(self):                       # override, reusing the parent
        return f"{super().describe()} truck carrying {self.load} t"

    def toll(self):                           # override, replacing fully
        return 50 + 30 * self.load

for v in [Vehicle("Activa"), Truck("Ashok Leyland", 12)]:
    print(f"{v.describe():<38} toll: Rs {v.toll()}")

# Example 4: isinstance and issubclass
print("--- Example 4: isinstance and issubclass ---")
class Vehicle:
    pass

class Car(Vehicle):
    pass

class Bike(Vehicle):
    pass

car, bike = Car(), Bike()
print("car is a Car:", isinstance(car, Car))
print("car is a Vehicle:", isinstance(car, Vehicle))
print("bike is a Car:", isinstance(bike, Car))
print("Car subclass of Vehicle:", issubclass(Car, Vehicle))
print("Vehicle subclass of Car:", issubclass(Vehicle, Car))
print("Car's parent:", Car.__bases__[0].__name__)
print("Everything inherits from object:", issubclass(Bike, object))
