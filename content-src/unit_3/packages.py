"""Unit III, topic 19: Packages (predefined and user-defined)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    3,
    theory(
        """
        A **package** is a folder of modules grouped under one name, like `json`, `collections` or `urllib`. Packages organise large amounts of code into a tree (`urllib.parse`, `urllib.request`), and `pip` installs thousands more from PyPI. In this topic you'll use some built-in packages, build your own with `__init__.py`, and learn how `pip` and virtual environments keep projects tidy.
        """,
        [
            sec(
                "Modules vs packages",
                """
                - A **module** is a single `.py` file.
                - A **package** is a **folder** containing modules (and possibly sub-packages), usually with an `__init__.py` file.

                You import from packages with dots: `import urllib.parse`, `from collections import Counter`, `from shop.billing import invoice`. Each dot goes one level deeper into the folder tree.

                The standard library itself is organised this way: `json`, `email`, `urllib`, `xml`, `concurrent` and `importlib` are all packages. Third-party libraries such as `requests`, `numpy` and `pandas` are packages too, installed into your Python's `site-packages` folder.
                """,
                """
                shop/                  # package (a folder)
                    __init__.py
                    billing.py         # module shop.billing
                    tax.py             # module shop.tax

                from shop.billing import invoice
                """,
            ),
            sec(
                "Predefined packages: json, collections, urllib",
                """
                A few standard-library packages you'll use constantly:

                - **`json`**: converts between Python objects and JSON text, the format of almost every web API. `json.dumps(obj)` makes a string, `json.loads(text)` parses one, and `json.dump`/`json.load` work with files.
                - **`collections`**: specialised containers. `Counter` counts items, `defaultdict` creates missing keys automatically, `namedtuple` makes readable records, and `deque` is a fast double-ended queue.
                - **`urllib`**: works with URLs. `urllib.parse` splits and builds URLs and query strings (`urlparse`, `urlencode`, `quote`), and `urllib.request` downloads web pages.

                They're always installed with Python, so no `pip` is needed.
                """,
                """
                import json
                from collections import Counter
                from urllib.parse import urlencode

                json.dumps({"name": "Asha", "marks": 91})   # '{"name": "Asha", "marks": 91}'
                Counter("banana")                          # Counter({'a': 3, 'n': 2, 'b': 1})
                urlencode({"q": "python course"})          # 'q=python+course'
                """,
            ),
            sec(
                "Building your own package with __init__.py",
                """
                To make a package, create a folder and put modules inside it. Add an **`__init__.py`** file, which:

                - marks the folder as a regular package,
                - runs automatically the first time the package (or anything inside it) is imported,
                - can import key names so users can write `from shop import invoice` instead of `from shop.billing import invoice`.

                `__init__.py` is often empty or very short. Since Python 3.3, a folder without `__init__.py` also works (a "namespace package"), but including it is clearer and recommended for your own projects.

                Inside a package, modules can import each other with **relative imports**: `from .tax import GST_RATE` means "from the `tax` module in *this* package", and `..` refers to the parent package.
                """,
                """
                # shop/__init__.py
                from .billing import invoice     # re-export for convenience

                # shop/billing.py
                from .tax import GST_RATE        # relative import

                def invoice(amount):
                    return amount + amount * GST_RATE / 100
                """,
            ),
            sec(
                "pip and virtual environments",
                """
                **`pip`** installs third-party packages from **PyPI** (the Python Package Index):

                - `pip install requests` installs a package; `pip install requests==2.32.3` pins a version
                - `pip list` shows installed packages, and `pip uninstall requests` removes one
                - `pip freeze > requirements.txt` records your project's packages, and `pip install -r requirements.txt` reinstalls them elsewhere

                A **virtual environment** is a private, per-project copy of Python's package folder, so project A can use Django 4 while project B uses Django 5:

                1. `python -m venv .venv` creates it
                2. `.venv\\Scripts\\activate` (Windows) or `source .venv/bin/activate` (macOS/Linux) activates it
                3. `pip install ...` now installs only into this project

                Always create a venv per project and never commit the `.venv` folder to git.
                """,
                """
                C:\\project> python -m venv .venv
                C:\\project> .venv\\Scripts\\activate
                (.venv) C:\\project> pip install requests
                (.venv) C:\\project> pip freeze > requirements.txt
                """,
            ),
        ],
        [
            "A module is one `.py` file; a package is a folder of modules.",
            "Import from packages with dots: `from urllib.parse import urlencode`.",
            "`json`, `collections` and `urllib` are standard-library packages; no install needed.",
            "`__init__.py` marks a regular package and runs when the package is first imported.",
            "Relative imports (`from .tax import X`) refer to modules in the same package.",
            "`pip install` adds packages from PyPI; `requirements.txt` records them.",
            "Use one virtual environment per project: `python -m venv .venv`.",
        ],
        [
            "Running a module inside a package directly (`python shop/billing.py`), which breaks relative imports; use `python -m shop.billing`.",
            "Installing packages globally instead of in a virtual environment, causing version conflicts.",
            "Committing the `.venv` folder to git instead of a `requirements.txt` file.",
            "Forgetting to activate the virtual environment, so `pip install` goes into the wrong Python.",
            "Naming your package after a standard one, such as a folder called `json`.",
        ],
    ),
    [
        ex(
            "json: talking to web APIs",
            '''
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
            ''',
            """
            `json.dumps` turns a Python dictionary into JSON text; notice how `True` becomes `true` and `None` becomes `null`. `indent=2` pretty-prints it. `json.loads` does the reverse, turning a JSON reply (like one from a train-status API) back into a dictionary you can index.
            """,
        ),
        ex(
            "collections: Counter, defaultdict, namedtuple, deque",
            '''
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
            ''',
            """
            `Counter` counts items and `most_common` ranks them. `defaultdict(list)` creates an empty list the first time a city appears, so no `if` check is needed. `namedtuple` makes records readable by name or position. `deque` adds and removes at both ends quickly, ideal for a queue.
            """,
        ),
        ex(
            "urllib.parse: working with URLs",
            '''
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
            ''',
            """
            `urlparse` splits a URL into scheme, host, path and query, and `parse_qs` turns the query string into a dictionary of lists. `urlencode` builds a query string from a dictionary (spaces become `+`), and `quote` escapes special characters so text is safe inside a URL. All of this works offline.
            """,
        ),
        ex(
            "Build your own package",
            '''
            import os, sys, tempfile

            # The browser has no project folder, so we create shop/ in the virtual file system.
            root = tempfile.mkdtemp()
            files = {
                "shop/__init__.py": "from .billing import invoice\\nprint('shop package loaded')\\n",
                "shop/tax.py": "GST_RATE = 18\\n",
                "shop/billing.py": "from .tax import GST_RATE\\n\\ndef invoice(amount):\\n    return round(amount * (100 + GST_RATE) / 100, 2)\\n",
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
            ''',
            """
            We create a `shop` folder with `__init__.py`, `tax.py` and `billing.py`. `billing.py` uses the relative import `from .tax import GST_RATE`, and `__init__.py` re-exports `invoice`, so `shop.invoice(1000)` works. Importing `shop` runs `__init__.py` once, which prints the "loaded" message. On your PC you'd simply create these files in your project folder.
            """,
        ),
    ],
    [
        mcq(
            "What is the main difference between a module and a package?",
            ["A package is a folder of modules", "A package is a single .py file", "Modules can't be imported", "Packages can only contain classes"],
            "A package is a folder of modules",
            "A module is one `.py` file, and a package groups related modules in a folder (usually with `__init__.py`).",
        ),
        mcq(
            "What does `from .tax import GST_RATE` mean inside a package module?",
            [
                "Import GST_RATE from the tax module in the same package",
                "Import from a hidden file called .tax",
                "Import from the standard library",
                "It is a syntax error",
            ],
            "Import GST_RATE from the tax module in the same package",
            "A leading dot makes the import relative to the current package; `..` would refer to the parent package.",
        ),
        mcq(
            "Which command creates a virtual environment in a folder called `.venv`?",
            ["python -m venv .venv", "pip install venv", "python venv create", "pip freeze .venv"],
            "python -m venv .venv",
            "The built-in `venv` module creates an isolated environment. Activate it, and `pip install` then installs only into it.",
        ),
        mcq(
            "Which `collections` class creates missing dictionary keys automatically?",
            ["defaultdict", "Counter", "deque", "namedtuple"],
            "defaultdict",
            "`defaultdict(factory)` calls the factory (for example `list` or `int`) to create a value whenever a missing key is accessed.",
        ),
        out(
            "What is printed?",
            '''
            import json
            data = json.loads('{"a": 1, "b": [true, null]}')
            print(data["b"], type(data).__name__)
            ''',
            "JSON `true` becomes Python `True` and `null` becomes `None`, and a JSON object becomes a dictionary.",
        ),
        out(
            "What is the output?",
            '''
            from collections import Counter
            c = Counter("mississippi")
            print(c["s"], c.most_common(1))
            ''',
            "There are four `s` letters. `most_common(1)` returns the top item; `i` and `s` both appear 4 times, and the one counted first (`i`) wins the tie.",
        ),
        out(
            "What does this print?",
            '''
            from urllib.parse import urlparse
            u = urlparse("https://pylearn-demo.vercel.app/learn/3/packages?tab=theory")
            print(u.netloc, u.path.split("/")[-1], u.query)
            ''',
            "`netloc` is the host, the last part of the path is `packages`, and `query` is everything after the `?`.",
        ),
        fill(
            "Fill in the function that converts a Python dictionary to JSON text.",
            '''
            import json
            text = json.____({"city": "Kochi"})
            print(text)
            ''',
            "dumps",
            "`json.dumps` (dump to string) returns JSON text; `json.loads` does the reverse.",
        ),
        fill(
            "Fill in the class that counts how often each item appears.",
            '''
            from collections import ____
            print(Counter("aabbbc").most_common(1))
            ''',
            "Counter",
            "`Counter(iterable)` builds a mapping from each item to its count, so `most_common(1)` gives `[('b', 3)]`.",
        ),
        fill(
            "Fill in the special file name that marks a folder as a regular package.",
            '''
            # shop/
            #     ____
            #     billing.py
            print("package layout")
            ''',
            "__init__.py",
            "`__init__.py` makes the folder a regular package and runs when the package is first imported.",
        ),
    ],
    [
        iv(
            "basic",
            "What is a package in Python?",
            """
            A package is a **directory of modules** that can be imported as a unit, with dotted names: `import shop.billing`, `from urllib.parse import urlencode`. A regular package contains an `__init__.py` file, which runs when the package is first imported.

            Packages organise large codebases into a hierarchy, avoid name clashes between modules, and are the unit that `pip` installs and distributes.

            💡 Interview tip: mention both the folder structure and that pip distributes packages; it covers code organisation and tooling.
            """,
        ),
        iv(
            "basic",
            "What is `__init__.py` used for?",
            """
            - It marks a directory as a **regular package**.
            - Its code runs **once**, when the package is first imported, so it can initialise package-level settings.
            - It can **re-export** names for a cleaner API: `from .billing import invoice` lets users write `from shop import invoice`.
            - It can define `__all__` to control `from shop import *`.

            Since Python 3.3, folders without it work as namespace packages, but an explicit `__init__.py` is clearer.

            💡 Interview tip: mention namespace packages (PEP 420); knowing the 3.3 change shows depth.
            """,
        ),
        iv(
            "basic",
            "What is pip?",
            """
            `pip` is Python's **package installer**. It downloads packages from **PyPI** and installs them into your environment:

            ```bash
            pip install requests
            pip install "django>=5,<6"
            pip list
            pip freeze > requirements.txt
            pip install -r requirements.txt
            ```

            Running it as `python -m pip ...` guarantees that it installs into the same Python you're using.

            💡 Interview tip: recommending `python -m pip` shows you've been bitten by multiple Python installations.
            """,
        ),
        iv(
            "basic",
            "Why should you use a virtual environment?",
            """
            A virtual environment gives each project its **own isolated set of packages**:

            - different projects can use different versions of the same library
            - installing packages never breaks system tools or other projects
            - `requirements.txt` from a venv lists exactly what the project needs, which makes it reproducible

            ```bash
            python -m venv .venv
            .venv\\Scripts\\activate     # Windows
            ```

            💡 Interview tip: add "never commit `.venv` to git, commit `requirements.txt`"; it's practical team knowledge.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between absolute and relative imports?",
            """
            - **Absolute** imports use the full path from the project root: `from shop.tax import GST_RATE`.
            - **Relative** imports use dots relative to the current package: `from .tax import GST_RATE` (same package) or `from ..utils import fmt` (parent package).

            Relative imports only work inside packages, and fail if you run the module directly as a script (`ImportError: attempted relative import with no known parent package`). Run it with `python -m shop.billing` instead. PEP 8 generally prefers absolute imports for clarity.

            💡 Interview tip: mention the `python -m` fix; it's the solution to one of the most common import errors.
            """,
        ),
        iv(
            "intermediate",
            "What is `requirements.txt` and how is it different from `pyproject.toml`?",
            """
            **`requirements.txt`** is a simple list of packages (usually with pinned versions) used to recreate an environment: `pip install -r requirements.txt`. It's ideal for deploying an application.

            **`pyproject.toml`** is the modern, standard configuration file for a Python **project or library**: it declares metadata, dependencies (often version ranges), the build system and tool settings (black, ruff, pytest).

            Many projects use both: `pyproject.toml` for declared dependencies, and a lock file or pinned `requirements.txt` for exact versions.

            💡 Interview tip: mention lock files (`uv.lock`, `poetry.lock`); it shows awareness of modern Python tooling.
            """,
        ),
        iv(
            "intermediate",
            "Name some useful modules in the `collections` package.",
            """
            - **`Counter`**: counts hashable items; `most_common(n)`.
            - **`defaultdict`**: dictionary with automatic default values.
            - **`namedtuple`**: immutable records with named fields.
            - **`deque`**: O(1) appends and pops at both ends; good for queues and sliding windows.
            - **`OrderedDict`**: order-aware dict with `move_to_end()`.
            - **`ChainMap`**: views several dictionaries as one (for example settings layered over defaults).

            💡 Interview tip: pair each with a real use (deque for BFS, Counter for word counts) to show practical knowledge.
            """,
        ),
        iv(
            "intermediate",
            "What does `if __name__ == \"__main__\"` look like for a package?",
            """
            A package can be run with `python -m package` if it contains a **`__main__.py`** file. Python executes that file as the program's entry point:

            ```
            shop/
                __init__.py
                __main__.py    # runs for: python -m shop
            ```

            Similarly, `python -m shop.billing` runs a single module inside the package with the correct package context, so relative imports work.

            💡 Interview tip: mention that `pip` and `venv` themselves are run this way (`python -m pip`, `python -m venv`).
            """,
        ),
        iv(
            "advanced",
            "What is a namespace package?",
            """
            A **namespace package** (PEP 420, Python 3.3+) is a package **without `__init__.py`**. Its contents can be spread across several directories on `sys.path`, and Python merges them into one logical package.

            This lets separate distributions contribute subpackages to a shared namespace, such as company plugins `acme.billing` and `acme.reports` installed independently. Trade-offs: no package-level initialisation code, and slightly slower imports because every path entry must be scanned.

            For ordinary applications, regular packages with `__init__.py` are simpler and clearer.

            💡 Interview tip: the plugin-namespace example explains *why* the feature exists; use it.
            """,
        ),
        iv(
            "advanced",
            "How do you publish your own package to PyPI?",
            """
            1. Lay out the project with `pyproject.toml` (name, version, dependencies, build backend such as `hatchling` or `setuptools`) and a `src/yourpkg/` folder.
            2. Build the distributions: `python -m build` creates a source distribution and a **wheel** in `dist/`.
            3. Upload with `twine upload dist/*` (test first on TestPyPI), or use trusted publishing from CI.
            4. Users install it with `pip install yourpkg`.

            Follow semantic versioning and include a README and a licence.

            💡 Interview tip: mentioning wheels and TestPyPI shows you understand the packaging pipeline end to end.
            """,
        ),
    ],
    [
        prob(
            "pkg-json-roundtrip",
            "JSON round trip",
            "easy",
            """
            Write `top_scorer(json_text)` that parses a JSON array of objects like `[{"name": "Asha", "marks": 91}, ...]` and returns the name of the student with the highest marks. For an empty array return `None`.

            **Example:** `top_scorer('[{"name": "Asha", "marks": 91}, {"name": "Ravi", "marks": 95}]')` returns `"Ravi"`.
            """,
            "top_scorer",
            '''
            import json


            def top_scorer(json_text):
                """Return the name with the highest marks, or None."""
                return None
            ''',
            [
                ("""('[{"name": "Asha", "marks": 91}, {"name": "Ravi", "marks": 95}]',)""", "'Ravi'"),
                ("""('[{"name": "Zoya", "marks": 70}]',)""", "'Zoya'"),
                ("('[]',)", "None"),
                ("""('[{"name": "A", "marks": 50}, {"name": "B", "marks": 88}, {"name": "C", "marks": 12}]',)""", "'B'"),
                ("""('[{"name": "X", "marks": -1}, {"name": "Y", "marks": -5}]',)""", "'X'"),
            ],
            [
                "`json.loads(json_text)` gives a list of dictionaries.",
                "`max(students, key=lambda s: s[\"marks\"])` finds the best one; guard the empty list first.",
            ],
            '''
            import json


            def top_scorer(json_text):
                """Return the name with the highest marks, or None."""
                students = json.loads(json_text)       # JSON text -> list of dicts
                if not students:
                    return None
                best = max(students, key=lambda s: s["marks"])
                return best["name"]
            ''',
        ),
        prob(
            "pkg-group-defaultdict",
            "Group words by first letter",
            "medium",
            """
            Write `group_by_letter(words)` that uses `collections.defaultdict(list)` to group words by their **lowercase first letter**, and returns an ordinary `dict` whose lists are sorted alphabetically. Ignore empty strings.

            **Example:** `group_by_letter(["mango", "Apple", "melon", "avocado"])` returns `{"m": ["mango", "melon"], "a": ["Apple", "avocado"]}`.
            """,
            "group_by_letter",
            '''
            from collections import defaultdict


            def group_by_letter(words):
                """Return {first letter: sorted words}."""
                return {}
            ''',
            [
                ('(["mango", "Apple", "melon", "avocado"],)', "{'m': ['mango', 'melon'], 'a': ['Apple', 'avocado']}"),
                ('(["kiwi"],)', "{'k': ['kiwi']}"),
                ("([],)", "{}"),
                ('(["", "banana", ""],)', "{'b': ['banana']}"),
                ('(["cherry", "Cabbage", "carrot"],)', "{'c': ['Cabbage', 'carrot', 'cherry']}"),
            ],
            [
                "`groups = defaultdict(list)` lets you write `groups[key].append(word)` without checking for the key.",
                "Skip words where `not word`; at the end return `{k: sorted(v) for k, v in groups.items()}`.",
            ],
            '''
            from collections import defaultdict


            def group_by_letter(words):
                """Return {first letter: sorted words}."""
                groups = defaultdict(list)
                for word in words:
                    if not word:
                        continue                         # ignore empty strings
                    groups[word[0].lower()].append(word)
                return {letter: sorted(ws) for letter, ws in groups.items()}
            ''',
        ),
        prob(
            "pkg-query-string",
            "Parse a query string",
            "hard",
            """
            Write `query_params(url)` that returns the URL's query parameters as a dictionary of **single values** (if a key appears several times, keep the **last** value), with numeric values converted to `int`. Use `urllib.parse.urlparse` and `parse_qs`.

            **Example:** `query_params("https://shop.in/search?q=kurta&page=2&size=M")` returns `{"q": "kurta", "page": 2, "size": "M"}`.
            """,
            "query_params",
            '''
            from urllib.parse import urlparse, parse_qs


            def query_params(url):
                """Return {key: last value} with digit-only values as int."""
                return {}
            ''',
            [
                ('("https://shop.in/search?q=kurta&page=2&size=M",)', "{'q': 'kurta', 'page': 2, 'size': 'M'}"),
                ('("https://a.com/?x=1&x=7",)', "{'x': 7}"),
                ('("https://a.com/home",)', "{}"),
                ('("https://a.com/?city=New+Delhi&pin=110001",)', "{'city': 'New Delhi', 'pin': 110001}"),
                ('("https://a.com/?code=A12&n=007",)', "{'code': 'A12', 'n': 7}"),
            ],
            [
                "`parse_qs(urlparse(url).query)` gives `{key: [values]}`; take `values[-1]` for the last one.",
                "Convert with `int(v)` when `v.isdigit()` is True.",
            ],
            '''
            from urllib.parse import urlparse, parse_qs


            def query_params(url):
                """Return {key: last value} with digit-only values as int."""
                result = {}
                for key, values in parse_qs(urlparse(url).query).items():
                    value = values[-1]                         # last occurrence wins
                    result[key] = int(value) if value.isdigit() else value
                return result
            ''',
        ),
    ],
    [
        "Getting 'attempted relative import with no known parent package'? Ask me about `python -m`.",
        "Not sure whether you need a module or a package? Describe your project and I'll hint.",
        "Ask me how to set up a virtual environment for your project, step by step.",
        "Working with an API reply? I can nudge you through `json.loads` and reading the data.",
    ],
)
