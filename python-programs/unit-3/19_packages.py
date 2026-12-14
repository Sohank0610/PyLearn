"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 19: Packages (predefined and user-defined)
Sub-points: json, collections, __init__.py, building a package, relative imports, pip, venv
How to run: python 19_packages.py
"""
import sys
import tempfile
from pathlib import Path

# Example 1: Predefined package - json
print("--- Example 1: json ---")
import json
data = {"name": "Rahul", "skills": ["Python", "SQL"]}
text = json.dumps(data)
print(text)
print(json.loads(text)["skills"][0])

# Example 2: collections
print("--- Example 2: collections ---")
from collections import Counter, namedtuple
print(Counter("mississippi").most_common(2))
Point = namedtuple("Point", "x y")
print(Point(2, 3))

# Example 3: Build a user-defined package at runtime
print("--- Example 3: own package ---")
root = Path(tempfile.mkdtemp())
pkg = root / "shop"
pkg.mkdir()
(pkg / "__init__.py").write_text('from .billing import total\n__version__ = "1.0"\n')
(pkg / "billing.py").write_text(
    "from .tax import gst\n"
    "def total(amount):\n"
    "    return amount + gst(amount)\n")
(pkg / "tax.py").write_text("def gst(amount):\n    return round(amount * 0.18, 2)\n")
sys.path.insert(0, str(root))
import shop
print("shop version:", shop.__version__)
print("total for 1000:", shop.total(1000))

# Example 4: submodule import
print("--- Example 4: submodule ---")
from shop.tax import gst
print("GST on 500:", gst(500))
# Install third-party packages:  python -m pip install requests
# Create a virtual env:         python -m venv .venv
