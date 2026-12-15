"""
PyLearn - Unit I: Introduction to Python
Topic 7: Lists
Sub-points: Accessing lists, Operations, Functions and methods, List comprehension
How to run: python 07_lists.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/lists).
"""

# Example 1: Class marks: access, slice and summarise
print("--- Example 1: Class marks: access, slice and summarise ---")
marks = [78, 92, 65, 88, 71, 95]

print("First:", marks[0], "| Last:", marks[-1])
print("Top three entries:", marks[:3])
print("Total:", sum(marks), "| Average:", round(sum(marks) / len(marks), 2))
print("Highest:", max(marks), "| Lowest:", min(marks))
print("Did anyone score 92?", 92 in marks)

for rank, m in enumerate(sorted(marks, reverse=True)[:3], start=1):
    print(f"Rank {rank}: {m}")

# Example 2: Shopping cart with list methods
print("--- Example 2: Shopping cart with list methods ---")
cart = ["rice", "dal"]
cart.append("ghee")
cart.insert(0, "atta")
cart.extend(["salt", "sugar"])
print("Cart:", cart)

removed = cart.pop()
print("Removed last item:", removed)
cart.remove("dal")
print("After removing dal:", cart)
print("Position of ghee:", cart.index("ghee"))
cart.sort()
print("Sorted cart:", cart)
print("Items in cart:", len(cart))

# Example 3: Copying lists: the shared-list trap
print("--- Example 3: Copying lists: the shared-list trap ---")
original = [10, 20, 30]
alias = original          # same list, second name
copy_ = original.copy()   # a new, independent list

alias.append(40)
print("original:", original)
print("alias:   ", alias)
print("copy_:   ", copy_)
print("alias is original?", alias is original)

scores = [3, 1, 2]
result = scores.sort()
print("sort() returned:", result, "| scores:", scores)
print("sorted() returned:", sorted([3, 1, 2]))

# Example 4: List comprehensions and a marks table
print("--- Example 4: List comprehensions and a marks table ---")
marks = [32, 78, 45, 91, 28, 66]
with_grace = [m + 5 for m in marks]
passed = [m for m in marks if m >= 35]
print("With 5 grace marks:", with_grace)
print("Passed:", passed, "->", len(passed), "students")

table = [
    ["Asha", 88, 92],
    ["Ravi", 75, 81],
    ["Meena", 93, 89],
]
for name, maths, science in table:
    print(f"{name:<6} total = {maths + science}")
print("Ravi's science mark:", table[1][2])
