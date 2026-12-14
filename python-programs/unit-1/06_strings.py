"""
PyLearn - Unit I: Introduction to Python
Topic 6: String manipulation
Sub-points: accessing strings (index, slice), basic operations, methods, f-strings
How to run: python 06_strings.py
"""

# Example 1: Indexing and slicing
print("--- Example 1: Index and slice ---")
s = "PyLearn"
print(s[0], s[-1])
print(s[0:2], s[2:])
print(s[::-1])

# Example 2: Operations
print("--- Example 2: Operations ---")
first, last = "Virat", "Kohli"
full = first + " " + last
print(full)
print("-" * 10)
print(len(full), "Kohli" in full)

# Example 3: Methods
print("--- Example 3: Methods ---")
msg = "  Happy Diwali, Happy New Year  "
print(msg.strip())
print(msg.strip().upper())
print(msg.count("Happy"))
print(msg.strip().replace("Happy", "Joyful"))
print(msg.split(","))
print("-".join(["2026", "12", "14"]))

# Example 4: Palindrome check and f-strings
print("--- Example 4: Palindrome ---")
def is_palindrome(word):
    clean = word.lower().replace(" ", "")
    return clean == clean[::-1]

for w in ("Madam", "Nitin", "Python"):
    print(f"{w!r:10} palindrome? {is_palindrome(w)}")
