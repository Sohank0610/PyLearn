"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 16: Built-in modules and importing modules
Sub-points: import, from-import, as, math, datetime, os, sys, dir()
How to run: python 16_builtin_modules_importing.py
"""

# Example 1: import module
print("--- Example 1: math ---")
import math
print(math.sqrt(144), math.pi.__round__(4), math.factorial(5))

# Example 2: from ... import ... as
print("--- Example 2: from-import ---")
from math import ceil, floor as round_down
print(ceil(4.2), round_down(4.8))

# Example 3: datetime and os
print("--- Example 3: datetime/os ---")
from datetime import date, timedelta
d = date(2026, 1, 26)
print("Republic Day:", d.strftime("%d %B %Y"))
print("100 days later:", d + timedelta(days=100))
import os
print("Path separator:", repr(os.sep))

# Example 4: Exploring modules
print("--- Example 4: dir/sys ---")
import sys
print("math has gcd?", "gcd" in dir(math))
print("Python looks for modules in", len(sys.path), "places")
