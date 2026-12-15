"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 18: User-defined functions and module structure
Sub-points: Writing a module, Importing your module, __name__ == \"__main__\"
How to run: python 18_user_defined_modules.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/3/user-defined-modules).
"""

# Example 1: Create and import your own module
print("--- Example 1: Create and import your own module ---")
import os, sys, tempfile

# In the browser there's no project folder, so we write mymath.py
# into Python's virtual file system and add that folder to sys.path.
source = """PI = 3.14159

def area_circle(r):
    return round(PI * r * r, 2)

def perimeter_circle(r):
    return round(2 * PI * r, 2)
"""
folder = tempfile.mkdtemp()
with open(os.path.join(folder, "mymath.py"), "w") as f:
    f.write(source)
sys.path.insert(0, folder)
sys.modules.pop("mymath", None)    # forget any older copy

import mymath
print("Area of r=7:", mymath.area_circle(7))
print("Perimeter of r=7:", mymath.perimeter_circle(7))
print("Module name:", mymath.__name__, "| file:", os.path.basename(mymath.__file__))

# Example 2: Three ways to import your module
print("--- Example 2: Three ways to import your module ---")
import os, sys, tempfile

source = """
\"\"\"Converters for Indian units.\"\"\"
PAISE_PER_RUPEE = 100

def to_paise(rupees):
    return int(round(rupees * PAISE_PER_RUPEE))

def lakh_to_number(lakhs):
    return int(lakhs * 100_000)
"""
folder = tempfile.mkdtemp()
with open(os.path.join(folder, "units.py"), "w") as f:
    f.write(source)
sys.path.insert(0, folder)
sys.modules.pop("units", None)

import units
from units import to_paise
import units as u
print("Docstring:", units.__doc__)
print("Rs 49.99 in paise:", to_paise(49.99))
print("2.5 lakh =", u.lakh_to_number(2.5))
print("Public names:", [n for n in dir(units) if not n.startswith("_")])

# Example 3: The main guard: imported vs run directly
print("--- Example 3: The main guard: imported vs run directly ---")
import os, runpy, sys, tempfile

source = """def greet(name):
    return f"Namaste, {name}!"

print("Top-level code runs, __name__ =", __name__)

if __name__ == "__main__":
    print("Main guard: running a self-test ->", greet("Tester"))
"""
folder = tempfile.mkdtemp()
path = os.path.join(folder, "greeter.py")
with open(path, "w") as f:
    f.write(source)
sys.path.insert(0, folder)
sys.modules.pop("greeter", None)

print("1) Importing the module:")
import greeter
print("   greet() still works:", greeter.greet("Asha"))
print("2) Running it like 'python greeter.py':")
runpy.run_path(path, run_name="__main__")

# Example 4: A well-structured module
print("--- Example 4: A well-structured module ---")
import os, sys, tempfile

source = """
\"\"\"Billing helpers: GST on invoices.\"\"\"
import math

GST_RATE = 18          # percent (a constant)

def gst(amount):
    \"\"\"Return the GST on an amount, rounded up to the rupee.\"\"\"
    return math.ceil(amount * GST_RATE / 100)

if __name__ == "__main__":
    print("demo:", gst(1000))
"""
folder = tempfile.mkdtemp()
with open(os.path.join(folder, "billing.py"), "w") as f:
    f.write(source)
sys.path.insert(0, folder)
sys.modules.pop("billing", None)

import billing
print(billing.__doc__)
print("GST on 2499:", billing.gst(2499), "| rate:", billing.GST_RATE)
print("gst() docs:", billing.gst.__doc__)
