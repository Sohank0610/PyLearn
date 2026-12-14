"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 18: User-defined functions and the structure of Python modules
Sub-points: writing a module, importing it, __name__ == "__main__", module layout
How to run: python 18_user_defined_modules.py
"""
import importlib
import sys
import tempfile
from pathlib import Path

# We write a module file at runtime so this script is self-contained.
MODULE_CODE = '''"""mymath - a tiny user-defined module."""
PI = 3.14159                      # constant

def add(a, b):
    """Return a + b."""
    return a + b

def area_circle(r):
    return round(PI * r * r, 2)

if __name__ == "__main__":        # runs only when executed directly
    print("Testing mymath:", add(2, 3))
'''

tmp = Path(tempfile.mkdtemp())
(tmp / "mymath.py").write_text(MODULE_CODE)
sys.path.insert(0, str(tmp))

# Example 1: import the module
print("--- Example 1: import ---")
import mymath
print(mymath.add(10, 5), mymath.area_circle(2))

# Example 2: from-import
print("--- Example 2: from-import ---")
from mymath import PI, add
print(PI, add(1, 1))

# Example 3: __name__ when imported
print("--- Example 3: __name__ ---")
print("Inside mymath, __name__ =", mymath.__name__)
print("In this script, __name__ =", __name__)

# Example 4: docstrings and reload
print("--- Example 4: docs ---")
print(mymath.__doc__)
print(mymath.add.__doc__)
importlib.reload(mymath)
print("reloaded ok")
