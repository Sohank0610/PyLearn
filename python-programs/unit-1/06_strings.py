"""
PyLearn - Unit I: Introduction to Python
Topic 6: String manipulation
Sub-points: Accessing strings, Basic operations, String methods, f-strings
How to run: python 06_strings.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/strings).
"""

# Example 1: Indexing and slicing a train number
print("--- Example 1: Indexing and slicing a train number ---")
train = "12951-MUMBAI RAJDHANI"

print("First character:", train[0])
print("Last character:", train[-1])
print("Train number:", train[:5])
print("Train name:", train[6:])
print("Last 8 characters:", train[-8:])
print("Every 3rd character:", train[::3])
print("Length:", len(train))

# Example 2: Cleaning and formatting user input
print("--- Example 2: Cleaning and formatting user input ---")
raw_name = "   aRJun   mEHTA  "
raw_email = " Arjun.Mehta@Example.COM "

name = raw_name.strip().title()
email = raw_email.strip().lower()
print(f"Name: '{name}'")
print(f"Email: '{email}'")
print("Gmail user?", email.endswith("@gmail.com"))
print("Position of @:", email.find("@"))
print("Username:", email[:email.find("@")])
print("Shouting:", name.upper().replace(" ", "_"))

# Example 3: split, join and count: word statistics
print("--- Example 3: split, join and count: word statistics ---")
sentence = "India won the match and India won the series"

words = sentence.split()
print("Words:", words)
print("Number of words:", len(words))
print("'India' appears", sentence.count("India"), "times")
print("Joined with dashes:", "-".join(words[:4]))

csv_line = "Asha,21,Pune,BCA"
name, age, city, course = csv_line.split(",")
print(f"{name} ({age}) studies {course} in {city}")

# Example 4: Palindrome check and an f-string bill
print("--- Example 4: Palindrome check and an f-string bill ---")
def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

for t in ["Madam", "Never odd or even", "Python"]:
    print(f"{t!r:22} palindrome? {is_palindrome(t)}")

items = [("Notebook", 3, 45.0), ("Pen", 10, 12.5), ("Geometry box", 1, 249.0)]
total = 0
for name, qty, price in items:
    line = qty * price
    total += line
    print(f"{name:<14}{qty:>3} x {price:>7.2f} = {line:>8.2f}")
print(f"{'TOTAL':<14}{total:>24,.2f}")
