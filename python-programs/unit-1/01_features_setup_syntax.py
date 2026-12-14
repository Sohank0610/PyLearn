"""
PyLearn - Unit I: Introduction to Python
Topic 1: Features of Python, setting up path, basic syntax
Sub-points: features, PATH setup, REPL vs script, comments, indentation, print(), keywords
How to run: python 01_features_setup_syntax.py
"""
import keyword
import sys

# Example 1: Hello, Python (print and comments)
print("--- Example 1: Hello ---")
print("Namaste, PyLearn!")  # a single-line comment
print("Python version:", sys.version.split()[0])

# Example 2: Indentation defines blocks (no braces)
print("--- Example 2: Indentation ---")
marks = 72
if marks >= 40:
    print("Pass")       # indented = inside the if block
    print("Well done")
print("Block over")     # back to the left = outside

# Example 3: Keywords and identifiers
print("--- Example 3: Keywords ---")
print("Number of keywords:", len(keyword.kwlist))
print("Is 'for' a keyword?", keyword.iskeyword("for"))
print("Is 'total_marks' a valid identifier?", "total_marks".isidentifier())
print("Is '2nd_place' a valid identifier?", "2nd_place".isidentifier())

# Example 4: Dynamic typing - same name, different types
print("--- Example 4: Dynamic typing ---")
x = 10
print(x, type(x).__name__)
x = "ten"
print(x, type(x).__name__)

# Setting up PATH on Windows (read, don't run):
#   1. Install from python.org and tick "Add python.exe to PATH".
#   2. Open a new terminal and type:  python --version
#   3. If it fails: Settings > System > About > Advanced system settings >
#      Environment Variables > Path > add C:\Users\<you>\AppData\Local\Programs\Python\Python312\
