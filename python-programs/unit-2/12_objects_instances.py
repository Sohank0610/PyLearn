"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 12: Objects as instances of classes
Sub-points: Creating objects, self, __str__ and __repr__, isinstance()
How to run: python 12_objects_instances.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/2/objects-instances).
"""

# Example 1: Many students, independent state
print("--- Example 1: Many students, independent state ---")
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return round(sum(self.marks) / len(self.marks), 2)

asha = Student("Asha", [88, 92, 79])
ravi = Student("Ravi", [65, 70, 72])

asha.marks.append(95)              # changes only Asha
print(asha.name, asha.marks, asha.average())
print(ravi.name, ravi.marks, ravi.average())
print("Same as Student.average(ravi)?", Student.average(ravi) == ravi.average())

# Example 2: __str__ and __repr__
print("--- Example 2: __str__ and __repr__ ---")
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"{self.name} - average {sum(self.marks) / len(self.marks):.1f}"

    def __repr__(self):
        return f"Student({self.name!r}, {self.marks!r})"

s = Student("Meena", [90, 85, 95])
print(s)                 # uses __str__
print(repr(s))           # uses __repr__
print([s])               # lists show their items with __repr__
print(f"Topper: {s} | debug: {s!r}")

# Example 3: Identity: is, == and id()
print("--- Example 3: Identity: is, == and id() ---")
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p1 = Point(2, 3)
p2 = p1                 # second name for the same object
p3 = Point(2, 3)        # separate object, same data

p2.x = 10
print("p1.x after changing p2.x:", p1.x)
print("p1 is p2:", p1 is p2, "| same id:", id(p1) == id(p2))
print("p1 is p3:", p1 is p3)
print("p1 == p3:", p1 == p3, "(no __eq__, so == compares identity)")

# Example 4: isinstance() for safe processing
print("--- Example 4: isinstance() for safe processing ---")
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

records = [Student("Asha", [91, 88]), "not a student", 42, Student("Kabir", [55, 61])]

for item in records:
    if isinstance(item, Student):
        print(f"{item.name}: best mark {max(item.marks)}")
    else:
        print(f"Skipping {item!r} ({type(item).__name__})")

print(isinstance(3.5, (int, float)), isinstance("3.5", (int, float)))
