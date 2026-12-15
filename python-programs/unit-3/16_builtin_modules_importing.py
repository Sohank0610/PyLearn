"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 16: Built-in modules and importing
Sub-points: import and from-import, math, datetime, os, sys, dir() and help()
How to run: python 16_builtin_modules_importing.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/3/builtin-modules-importing).
"""

# Example 1: Three ways to import
print("--- Example 1: Three ways to import ---")
import math
from math import sqrt, pi
from math import factorial as fact
import datetime as dt

print("math.floor(7.8) =", math.floor(7.8))
print("math.ceil(7.2)  =", math.ceil(7.2))
print("sqrt(144) =", sqrt(144))
print("pi to 3 places =", round(pi, 3))
print("fact(6) =", fact(6))
print("Independence Day 1947 was a", dt.date(1947, 8, 15).strftime("%A"))

# Example 2: Solving everyday problems with math
print("--- Example 2: Solving everyday problems with math ---")
import math

students, seats_per_bus = 130, 40
print("Buses needed:", math.ceil(students / seats_per_bus))

print("GCD of 48 and 36:", math.gcd(48, 36))
print("LCM of 4 and 6:", math.lcm(4, 6))
print("Handshakes in a team of 11:", math.comb(11, 2))
print("Ways to arrange 5 books:", math.factorial(5))

angle = 30
print(f"sin({angle} degrees) = {math.sin(math.radians(angle)):.2f}")
print("Floats compared safely:", math.isclose(0.1 + 0.2, 0.3))

# Example 3: Dates with datetime
print("--- Example 3: Dates with datetime ---")
from datetime import date, timedelta

exam = date(2026, 3, 10)
results = exam + timedelta(days=45)
print("Exam:", exam.strftime("%d %B %Y"), "(" + exam.strftime("%A") + ")")
print("Results expected:", results.strftime("%d-%m-%Y"))

diwali = date(2026, 11, 8)
gap = diwali - exam
print("Days from exam to Diwali:", gap.days)

birthday = date(2005, 6, 21)
age_days = (exam - birthday).days
print("Age on exam day:", age_days // 365, "years (approx.)")
print("Is 2028 a leap year?", date(2028, 3, 1) - date(2028, 2, 1) == timedelta(days=29))

# Example 4: os, sys and exploring a module
print("--- Example 4: os, sys and exploring a module ---")
import math
import os
import sys

name, extension = os.path.splitext("marks_2026.csv")
print("File name:", name, "| extension:", extension)
print("Base name:", os.path.basename("reports/sem1/marks_2026.csv"))
print("Python major version:", sys.version_info.major)
print("Search path is a list?", isinstance(sys.path, list))
print("math imported and cached?", "math" in sys.modules)

public = [n for n in dir(math) if not n.startswith("_")]
print("Has gcd and isqrt?", "gcd" in public, "isqrt" in public)
print("sqrt docs:", math.sqrt.__doc__)
