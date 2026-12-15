"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 19: Packages (predefined and user-defined)
Sub-points: Predefined packages, __init__.py, User-defined packages, pip and venv
How to run: python 19_packages.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/3/packages).
"""

# Example 1: json: talking to web APIs
print("--- Example 1: json: talking to web APIs ---")
import json

student = {"name": "Asha", "roll": 101, "marks": [88, 92, 79], "passed": True, "phone": None}
text = json.dumps(student)
print("As JSON text:", text)
print("Type:", type(text).__name__)

pretty = json.dumps({"city": "Pune", "pin": "411001"}, indent=2)
print(pretty)

api_reply = '{"train": "12951", "status": "On time", "delay_min": 0}'
data = json.loads(api_reply)
print("Status of", data["train"], "->", data["status"])

# Example 2: collections: Counter, defaultdict, namedtuple, deque
print("--- Example 2: collections: Counter, defaultdict, namedtuple, deque ---")
from collections import Counter, defaultdict, namedtuple, deque

votes = ["samosa", "vada pav", "dosa", "samosa", "vada pav", "samosa"]
print("Favourite snacks:", Counter(votes).most_common(2))

by_city = defaultdict(list)
for name, city in [("Asha", "Pune"), ("Ravi", "Delhi"), ("Meena", "Pune")]:
    by_city[city].append(name)
print("Grouped:", dict(by_city))

Train = namedtuple("Train", ["number", "name"])
t = Train("12951", "Mumbai Rajdhani")
print(t.name, "|", t[0])

queue = deque(["token 1", "token 2"])
queue.append("token 3")
print("Serving:", queue.popleft(), "| waiting:", list(queue))

# Example 3: urllib.parse: working with URLs
print("--- Example 3: urllib.parse: working with URLs ---")
from urllib.parse import urlparse, urlencode, parse_qs, quote

url = "https://pylearn-demo.vercel.app/learn/1/looping?tab=code&lang=en"
parts = urlparse(url)
print("Scheme:", parts.scheme)
print("Host:", parts.netloc)
print("Path:", parts.path)
print("Query:", parse_qs(parts.query))

params = {"q": "python for beginners", "page": 2}
print("Search URL: https://example.com/search?" + urlencode(params))
print("Safe text:", quote("marks & grades 2026"))

# Example 4: Build your own package
print("--- Example 4: Build your own package ---")
import os, sys, tempfile

# The browser has no project folder, so we create shop/ in the virtual file system.
root = tempfile.mkdtemp()
files = {
    "shop/__init__.py": "from .billing import invoice\nprint('shop package loaded')\n",
    "shop/tax.py": "GST_RATE = 18\n",
    "shop/billing.py": "from .tax import GST_RATE\n\ndef invoice(amount):\n    return round(amount * (100 + GST_RATE) / 100, 2)\n",
}
for path, code in files.items():
    os.makedirs(os.path.join(root, os.path.dirname(path)), exist_ok=True)
    with open(os.path.join(root, path), "w") as f:
        f.write(code)
sys.path.insert(0, root)
for name in ["shop", "shop.tax", "shop.billing"]:
    sys.modules.pop(name, None)

import shop
from shop.tax import GST_RATE
print("Invoice for Rs 1000:", shop.invoice(1000))
print("GST rate:", GST_RATE, "| billing module:", shop.billing.__name__)
