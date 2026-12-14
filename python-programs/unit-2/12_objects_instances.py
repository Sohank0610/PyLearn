"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 12: Objects as instances; creating classes and objects
Sub-points: self, multiple instances, __str__/__repr__, id(), isinstance
How to run: python 12_objects_instances.py
"""

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def __str__(self):
        return f"{self.name} (avg {self.average():.1f})"

    def __repr__(self):
        return f"Student({self.name!r}, {self.marks!r})"

# Example 1: Creating objects
print("--- Example 1: Objects ---")
s1 = Student("Arjun", [80, 90, 70])
s2 = Student("Meena", [95, 85, 99])
print(s1)
print(s2)

# Example 2: Independent state
print("--- Example 2: Independent ---")
s1.marks.append(100)
print(len(s1.marks), len(s2.marks))

# Example 3: __str__ vs __repr__
print("--- Example 3: str vs repr ---")
print(str(s1))
print(repr(s1))
print([s1, s2])

# Example 4: Identity and type checks
print("--- Example 4: identity ---")
s3 = s1
print(s3 is s1, s2 is s1)
print(id(s1) == id(s3))
print(isinstance(s1, Student), isinstance(5, Student))
