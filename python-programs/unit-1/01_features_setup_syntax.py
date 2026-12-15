"""
PyLearn - Unit I: Introduction to Python
Topic 1: Features of Python, setting up path, basic syntax
Sub-points: Features of Python, Setting up PATH, Basic syntax, print() and comments
How to run: python 01_features_setup_syntax.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/features-setup-syntax).
"""

# Example 1: Your first program
print("--- Example 1: Your first program ---")
# print() shows text on the screen
print("Namaste! Welcome to PyLearn.")
print("Python is fun", "and easy")      # commas add a space
print("Price:", 499, "rupees")           # numbers and text together
print("2026", "01", "26", sep="-")       # sep changes the separator
print()                                  # an empty line
print("Done!")

# Example 2: Dynamic typing in action
print("--- Example 2: Dynamic typing in action ---")
score = 98                # Python sees a whole number
print(score, type(score))

score = 98.5              # same name, now a decimal
print(score, type(score))

score = "ninety-eight"    # and now text
print(score, type(score))

is_topper = True
print(is_topper, type(is_topper))

# Example 3: Indentation decides the block
print("--- Example 3: Indentation decides the block ---")
marks = 72

if marks >= 35:
    print("Result: Pass")         # inside the if-block
    print("Well done!")           # also inside
print("Report printed.")          # outside: always runs

if marks >= 90:
    print("Grade: O")             # skipped, condition is False
print("End of report")

# Example 4: Keywords and valid identifiers
print("--- Example 4: Keywords and valid identifiers ---")
import keyword

print("Number of keywords:", len(keyword.kwlist))
print("First five:", keyword.kwlist[:5])

for word in ["class", "marks", "for", "total_marks"]:
    print(word, "-> keyword?", keyword.iskeyword(word))

for name in ["total_marks", "2student", "_count", "price-in-rs"]:
    print(name, "-> valid identifier?", name.isidentifier())
