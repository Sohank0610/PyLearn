"""
PyLearn - Unit I: Introduction to Python
Topic 8: Tuples
Sub-points: accessing, operations, functions and methods, packing/unpacking, immutability
How to run: python 08_tuples.py
"""

# Example 1: Creating and accessing
print("--- Example 1: Access ---")
point = (3, 4)
single = (5,)
print(point[0], point[-1], type(single).__name__)

# Example 2: Immutability
print("--- Example 2: Immutable ---")
days = ("Mon", "Tue", "Wed")
try:
    days[0] = "Sun"
except TypeError as e:
    print("Error:", e)

# Example 3: Packing, unpacking, returning many values
print("--- Example 3: Unpacking ---")
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([4, 9, 1, 7])
print("low:", low, "high:", high)
a, b = 1, 2
a, b = b, a
print("swapped:", a, b)

# Example 4: Methods and operations
print("--- Example 4: Methods ---")
t = (1, 2, 2, 3, 2)
print(t.count(2), t.index(3))
print(t + (4, 5))
print(len(t), sum(t), sorted(t))
