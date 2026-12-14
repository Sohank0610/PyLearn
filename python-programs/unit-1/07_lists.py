"""
PyLearn - Unit I: Introduction to Python
Topic 7: Lists
Sub-points: accessing, operations, functions and methods, comprehension, copying
How to run: python 07_lists.py
"""

# Example 1: Access and modify
print("--- Example 1: Access ---")
players = ["Rohit", "Gill", "Kohli", "Pant"]
print(players[1], players[-1], players[1:3])
players[3] = "Rahul"
print(players)

# Example 2: Methods
print("--- Example 2: Methods ---")
scores = [45, 12, 78, 33]
scores.append(90)
scores.insert(0, 5)
scores.remove(12)
last = scores.pop()
print(scores, "popped:", last)
scores.sort()
print("sorted:", scores)
print("max:", max(scores), "sum:", sum(scores), "len:", len(scores))

# Example 3: List comprehension
print("--- Example 3: Comprehension ---")
prices = [100, 250, 400, 80]
discounted = [p * 0.9 for p in prices if p > 90]
print(discounted)

# Example 4: Copying lists (shallow copy trap)
print("--- Example 4: Copying ---")
a = [1, 2, 3]
b = a          # same list
c = a.copy()   # new list
a.append(4)
print("a:", a, "b:", b, "c:", c)
