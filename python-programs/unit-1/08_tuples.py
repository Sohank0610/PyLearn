"""
PyLearn - Unit I: Introduction to Python
Topic 8: Tuples
Sub-points: Accessing tuples, Operations, Functions and methods, Packing and unpacking
How to run: python 08_tuples.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/tuples).
"""

# Example 1: Creating and reading tuples
print("--- Example 1: Creating and reading tuples ---")
republic_day = (26, 1, 1950)
single = ("only",)
not_a_tuple = ("only")

print("Day:", republic_day[0], "| Year:", republic_day[-1])
print("Month and year:", republic_day[1:])
print("Length:", len(republic_day))
print(type(single).__name__, type(not_a_tuple).__name__)
print("Joined:", republic_day + (11, 0))
print("1950 in tuple?", 1950 in republic_day)

# Example 2: Immutability: tuples can't change
print("--- Example 2: Immutability: tuples can't change ---")
coords = (19.07, 72.87)       # Mumbai latitude, longitude

try:
    coords[0] = 28.61
except TypeError as err:
    print("Error:", err)

updated = (28.61,) + coords[1:]   # build a new tuple instead
print("Original:", coords)
print("Updated: ", updated)

as_list = list(coords)
as_list.append(10.5)
print("Via a list:", tuple(as_list))

# Example 3: Packing, unpacking and swapping
print("--- Example 3: Packing, unpacking and swapping ---")
student = "Meena", 102, "BCA", 91.5      # packing
name, roll, course, marks = student     # unpacking
print(f"{name} (roll {roll}) - {course}: {marks}")

topper, *others = ("Asha", "Ravi", "Kabir", "Zoya")
print("Topper:", topper, "| Others:", others)

a, b = 5, 9
a, b = b, a
print("After swap: a =", a, ", b =", b)

for city, temp in [("Delhi", 41), ("Shimla", 22)]:
    print(f"{city}: {temp} degrees C")

# Example 4: Returning multiple values from a function
print("--- Example 4: Returning multiple values from a function ---")
def marks_report(marks):
    highest = max(marks)
    lowest = min(marks)
    average = round(sum(marks) / len(marks), 1)
    return highest, lowest, average     # one tuple

result = marks_report([72, 88, 95, 61, 79])
print("Returned:", result, type(result).__name__)

hi, lo, avg = marks_report([72, 88, 95, 61, 79])
print(f"Highest {hi}, lowest {lo}, average {avg}")

hours, minutes = divmod(200, 60)
print(f"200 minutes = {hours} h {minutes} min")
print("Count of 88:", (88, 72, 88).count(88))
