"""
PyLearn - Unit I: Introduction to Python
Topic 9: Dictionaries
Sub-points: accessing values, working with dictionaries, methods, iteration, comprehension
How to run: python 09_dictionaries.py
"""

# Example 1: Access with [] and get()
print("--- Example 1: Access ---")
student = {"name": "Ananya", "roll": 21, "city": "Pune"}
print(student["name"])
print(student.get("email", "not given"))

# Example 2: Add, update, delete
print("--- Example 2: Modify ---")
student["email"] = "ananya@example.com"
student["city"] = "Mumbai"
del student["roll"]
print(student)

# Example 3: Iterate
print("--- Example 3: Iterate ---")
prices = {"tea": 15, "samosa": 20, "coffee": 30}
for item, price in prices.items():
    print(f"{item:7} Rs {price}")
print("Menu items:", list(prices.keys()))

# Example 4: Word frequency counter
print("--- Example 4: Word count ---")
text = "to be or not to be"
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
print(freq)
squares = {n: n * n for n in range(1, 5)}
print(squares)
