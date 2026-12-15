"""
PyLearn - Unit I: Introduction to Python
Topic 9: Dictionaries
Sub-points: Accessing values, Working with dictionaries, Dictionary methods
How to run: python 09_dictionaries.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/dictionaries).
"""

# Example 1: Canteen menu: create, read and get
print("--- Example 1: Canteen menu: create, read and get ---")
menu = {"samosa": 15, "chai": 10, "vada pav": 20}

print("Menu:", menu)
print("Price of chai:", menu["chai"])
print("Price of dosa:", menu.get("dosa"))
print("Price of dosa (default):", menu.get("dosa", "not available"))
print("Number of items:", len(menu))
print("Is samosa on the menu?", "samosa" in menu)
print("Is 20 a key?", 20 in menu, "| Is 20 a value?", 20 in menu.values())

# Example 2: Updating a student record
print("--- Example 2: Updating a student record ---")
student = {"name": "Ravi", "roll": 104, "city": "Nagpur"}

student["marks"] = 81              # add a new key
student["city"] = "Pune"           # update an existing key
student.update({"course": "BCA", "marks": 86})
print("Updated:", student)

old_roll = student.pop("roll")
print("Removed roll:", old_roll)
del student["course"]
print("Final:", student)
print("Phone:", student.setdefault("phone", "not given"))
print("Keys now:", list(student.keys()))

# Example 3: Looping with items() and a dict comprehension
print("--- Example 3: Looping with items() and a dict comprehension ---")
marks = {"Asha": 92, "Ravi": 34, "Meena": 78, "Kabir": 29, "Zoya": 85}

for name, m in marks.items():
    status = "Pass" if m >= 35 else "Fail"
    print(f"{name:<6} {m:>3}  {status}")

passed = {name: m for name, m in marks.items() if m >= 35}
print("Passed:", passed)
print("Class average:", sum(marks.values()) / len(marks))
print("Topper:", max(marks, key=marks.get))
print("Sorted by marks:", sorted(marks, key=marks.get, reverse=True))

# Example 4: Word frequency counter
print("--- Example 4: Word frequency counter ---")
text = "the cat sat on the mat and the cat slept"

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1

print("Counts:", counts)
print("Unique words:", len(counts))
most = max(counts, key=counts.get)
print(f"Most common: '{most}' ({counts[most]} times)")

from collections import Counter
print("Top 2 with Counter:", Counter(text.split()).most_common(2))
