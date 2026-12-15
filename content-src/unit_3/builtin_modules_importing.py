"""Unit III, topic 16: Built-in modules and importing."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    3,
    theory(
        """
        A **module** is a file of Python code (functions, classes and variables) that you can reuse in other programs. Python ships with hundreds of ready-made modules in its **standard library**: `math` for calculations, `datetime` for dates, `os` for files and folders, `sys` for the interpreter itself. Learning to `import` them saves you from reinventing the wheel.
        """,
        [
            sec(
                "import, from-import and as",
                """
                There are three common ways to bring a module into your program:

                - `import math` loads the whole module; you use its contents with a prefix: `math.sqrt(16)`.
                - `from math import sqrt, pi` copies specific names into your program, so you write `sqrt(16)` directly.
                - `import datetime as dt` gives the module a shorter **alias**; `from math import factorial as fact` renames a single name.

                The prefix style (`math.sqrt`) is the clearest, because the reader always knows where a name came from. Avoid `from math import *`: it dumps every name into your program, can silently overwrite your own variables and makes code harder to read.

                Imports go at the **top** of the file. A module's code runs only once, the first time it's imported.
                """,
                """
                import math
                from math import sqrt, pi
                import datetime as dt

                math.floor(7.8)     # 7
                sqrt(81)            # 9.0
                dt.date(2026, 1, 26).year   # 2026
                """,
            ),
            sec(
                "The math module",
                """
                `math` provides mathematical functions and constants beyond the basic operators:

                - constants: `math.pi`, `math.e`, `math.inf`
                - rounding: `math.floor()` (down), `math.ceil()` (up), `math.trunc()` (towards zero)
                - powers and roots: `math.sqrt()`, `math.pow()`, `math.isqrt()` (integer square root)
                - number theory: `math.factorial()`, `math.gcd()`, `math.lcm()`, `math.comb(n, k)` (combinations)
                - trigonometry: `math.sin()`, `math.cos()` (in radians), and `math.radians()` to convert degrees
                - comparison: `math.isclose(a, b)` to compare floats safely

                `math.ceil` is handy for real problems like "how many buses for 130 students if each seats 40?": `math.ceil(130 / 40)` gives 4.
                """,
                """
                import math
                math.ceil(130 / 40)      # 4 buses
                math.gcd(48, 36)         # 12
                math.comb(11, 2)         # 55 handshakes in a team
                round(math.pi, 4)        # 3.1416
                """,
            ),
            sec(
                "datetime, os and sys",
                """
                - **`datetime`**: `date(2026, 8, 15)` creates a date, `timedelta(days=30)` represents a duration, and subtracting two dates gives a `timedelta`. `strftime("%d-%m-%Y")` formats a date as text, and `strptime()` parses text into a date. `date.today()` gives today's date.
                - **`os`**: talks to the operating system: `os.getcwd()` (current folder), `os.listdir()`, `os.makedirs()`, `os.environ` (environment variables), and `os.path` helpers such as `join()`, `exists()`, `basename()` and `splitext()`.
                - **`sys`**: information about the running interpreter: `sys.argv` (command-line arguments), `sys.path` (where modules are searched), `sys.version_info` and `sys.exit()`.

                `os.path.join()` uses the correct separator for each operating system, so prefer it to gluing paths with `"/"` by hand. The newer `pathlib` module offers an object-oriented alternative.
                """,
                """
                from datetime import date, timedelta
                exam = date(2026, 3, 10)
                exam - timedelta(days=7)          # one week before
                exam.strftime("%d %B %Y")         # '10 March 2026'

                import os, sys
                os.path.splitext("marks.csv")     # ('marks', '.csv')
                sys.version_info.major            # 3
                """,
            ),
            sec(
                "Exploring modules: dir() and help()",
                """
                You don't have to memorise every module. Python can tell you what's inside:

                - `dir(math)` lists all the names a module provides. Names starting with `_` are internal.
                - `help(math.gcd)` shows the documentation for a function: what it does and its parameters. Press `q` to leave the help screen in a terminal.
                - Every function has a `__doc__` attribute containing its docstring: `print(math.sqrt.__doc__)`.

                In the REPL, typing `math.` and pressing Tab shows suggestions, and IDEs like VS Code show the docs as you type. The official documentation at **docs.python.org** describes every standard-library module with examples, so get used to looking things up there.
                """,
                """
                import math
                "sqrt" in dir(math)       # True
                print(math.sqrt.__doc__)  # Return the square root of x.
                # help(math.gcd)          # full help text
                """,
            ),
            sec(
                "Where Python looks for modules",
                """
                When you write `import something`, Python searches these places **in order** and uses the first match:

                1. the **folder of the script** you're running (or the current folder in the REPL),
                2. folders listed in the `PYTHONPATH` environment variable,
                3. the **standard library** folders,
                4. the `site-packages` folder, where `pip install` puts third-party packages.

                The full list is in `sys.path`, a normal list that you can print (and even modify). Modules already imported are cached in `sys.modules`, which is why importing the same module twice doesn't run its code twice.

                A classic trap: naming your own file `random.py` or `math.py`. Because your folder is searched first, Python imports your file instead of the standard module, and things break mysteriously.
                """,
                """
                import sys
                for folder in sys.path[:3]:
                    print(folder)              # first places searched
                "math" in sys.modules          # True after import math
                """,
            ),
        ],
        [
            "A module is a reusable file of Python code; the standard library has hundreds.",
            "`import m` needs the `m.` prefix; `from m import x` brings in `x` directly; `as` creates an alias.",
            "Avoid `from module import *`; it hides where names come from.",
            "`math` has constants (`pi`), rounding (`floor`, `ceil`) and number theory (`gcd`, `factorial`).",
            "`datetime` handles dates, durations (`timedelta`) and formatting (`strftime`).",
            "`os` talks to the operating system; `sys` describes the interpreter (`sys.path`, `sys.argv`).",
            "`dir()` lists a module's names and `help()` shows documentation.",
            "Python searches the script's folder first, so never name your file after a standard module.",
        ],
        [
            "Naming your own file `math.py` or `random.py`, which hides the real module.",
            "Calling `sqrt(9)` after `import math` (without `from math import sqrt`), which raises a `NameError`.",
            "Using `from module import *` and accidentally overwriting your own variables.",
            "Forgetting that `math.sin()` and `math.cos()` expect radians, not degrees.",
            "Building file paths with `\"folder\" + \"\\\\\" + \"file\"` instead of `os.path.join()`.",
        ],
    ),
    [
        ex(
            "Three ways to import",
            '''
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
            ''',
            """
            `import math` keeps the `math.` prefix. `from math import sqrt, pi` lets us use those two names directly. `as` gives `factorial` the short name `fact` and `datetime` the alias `dt`. `strftime("%A")` turns a date into the name of its weekday.
            """,
        ),
        ex(
            "Solving everyday problems with math",
            '''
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
            ''',
            """
            `ceil` rounds up, which is exactly right for buses: 3.25 buses means you need 4. `gcd`, `lcm`, `comb` and `factorial` solve classic counting problems. Trigonometric functions need radians, so `math.radians` converts 30 degrees first. `isclose` avoids the floating-point trap where `0.1 + 0.2 == 0.3` is False.
            """,
        ),
        ex(
            "Dates with datetime",
            '''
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
            ''',
            """
            `date(year, month, day)` creates a fixed date, and adding a `timedelta` moves it forward. Subtracting two dates gives a `timedelta`, whose `.days` is the gap. `strftime` formats dates: `%d` day, `%m` month number, `%B` month name, `%Y` year and `%A` weekday. Fixed dates keep the output the same every day you run it.
            """,
        ),
        ex(
            "os, sys and exploring a module",
            '''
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
            ''',
            """
            `os.path` helpers split file names safely. `sys` reports the Python version and the module search path, and `sys.modules` caches every imported module. `dir(math)` lists the module's names (we hide the internal ones that start with `_`), and `__doc__` shows a function's built-in documentation, the same text `help()` displays.
            """,
        ),
    ],
    [
        mcq(
            "After `import math`, how do you call the square root function?",
            ["math.sqrt(25)", "sqrt(25)", "math->sqrt(25)", "import.sqrt(25)"],
            "math.sqrt(25)",
            "With a plain `import math`, every name needs the `math.` prefix. Only `from math import sqrt` allows `sqrt(25)`.",
        ),
        mcq(
            "Why is `from math import *` discouraged?",
            [
                "It can overwrite your own names and hides where names come from",
                "It is slower than normal imports",
                "It only imports constants",
                "It raises a SyntaxError",
            ],
            "It can overwrite your own names and hides where names come from",
            "A wildcard import copies every public name into your program, so readers can't tell where `sqrt` came from, and clashes go unnoticed.",
        ),
        mcq(
            "You saved your own program as `random.py`, and `import random` no longer works properly. Why?",
            [
                "Python finds your file first, because the script's folder is searched before the standard library",
                "random is not a real module",
                "File names can't contain the word random",
                "You must reinstall Python",
            ],
            "Python finds your file first, because the script's folder is searched before the standard library",
            "The script's folder is first in `sys.path`, so your `random.py` shadows the standard module. Rename your file.",
        ),
        mcq(
            "Which function shows the documentation of `math.gcd`?",
            ["help(math.gcd)", "doc(math.gcd)", "info(math.gcd)", "man(math.gcd)"],
            "help(math.gcd)",
            "`help()` prints a function's docstring and signature. `dir()` lists the names in a module.",
        ),
        out(
            "What is printed?",
            '''
            import math
            print(math.floor(-2.5), math.ceil(-2.5), math.trunc(-2.5))
            ''',
            "`floor` goes down to -3, `ceil` goes up to -2, and `trunc` drops the decimals towards zero, also giving -2.",
        ),
        out(
            "What is the output?",
            '''
            from datetime import date, timedelta
            d = date(2026, 12, 25)
            print((d + timedelta(days=7)).strftime("%d/%m/%Y"))
            ''',
            "Adding 7 days to 25 December 2026 crosses into the next year, giving 1 January 2027.",
        ),
        out(
            "What does this print?",
            '''
            import math as m
            from math import gcd
            print(m.factorial(4), gcd(18, 24), m.isqrt(50))
            ''',
            "`4!` is 24, the greatest common divisor of 18 and 24 is 6, and the integer square root of 50 is 7 (since 7 × 7 = 49).",
        ),
        fill(
            "Fill in the keyword that gives the module a shorter name.",
            '''
            import datetime ____ dt
            print(dt.date(2026, 1, 1).year)
            ''',
            "as",
            "`import module as alias` lets you refer to the module by the alias, here `dt`.",
        ),
        fill(
            "Fill in the math function that rounds up, so 7 groups are needed for 61 students in groups of 10.",
            '''
            import math
            print(math.____(61 / 10))
            ''',
            "ceil",
            "`math.ceil` rounds up to the next whole number: 6.1 becomes 7.",
        ),
        fill(
            "Fill in the built-in that lists the names inside a module.",
            '''
            import math
            names = ____(math)
            print("pi" in names)
            ''',
            "dir",
            "`dir(module)` returns a list of the names defined in that module, including `pi`.",
        ),
    ],
    [
        iv(
            "basic",
            "What is a module in Python?",
            """
            A module is simply a **`.py` file** containing definitions (functions, classes, variables) that other programs can import and reuse. Python has three kinds:

            - **built-in/standard library**: `math`, `os`, `datetime`, `json`, ...
            - **third-party**: installed with `pip`, such as `requests` and `numpy`
            - **user-defined**: your own `.py` files

            ```python
            import math
            math.sqrt(16)   # 4.0
            ```

            Modules organise code, avoid duplication and give each name a namespace.

            💡 Interview tip: mention namespaces; `math.sqrt` and `numpy.sqrt` can coexist because of them.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `import module` and `from module import name`?",
            """
            - `import math` binds the **module** name; you write `math.sqrt()`. It's clear where each name comes from and avoids clashes.
            - `from math import sqrt` binds the **function** name directly; you write `sqrt()`. It's shorter, but `sqrt` could clash with a name of your own.

            Both load the whole module into memory; the difference is only which names appear in your namespace. `from x import *` imports every public name and is discouraged.

            💡 Interview tip: correct the common myth that `from x import y` loads only part of the module.
            """,
        ),
        iv(
            "basic",
            "What are some commonly used built-in modules?",
            """
            - `math`: maths functions and constants
            - `random`: random numbers and choices
            - `datetime`: dates, times and durations
            - `os` / `pathlib`: files, folders and environment variables
            - `sys`: interpreter details, `argv`, `path`, `exit`
            - `json` / `csv`: reading and writing data formats
            - `collections`: `Counter`, `defaultdict`, `deque`, `namedtuple`
            - `re`: regular expressions
            - `itertools` / `functools`: iteration helpers and function tools

            💡 Interview tip: name one real task for each module you mention; it proves hands-on use.
            """,
        ),
        iv(
            "basic",
            "How do you find out what functions a module provides?",
            """
            - `dir(module)` lists every name in the module.
            - `help(module)` or `help(module.func)` prints the documentation.
            - `module.func.__doc__` gives the docstring as a string.
            - The official docs at docs.python.org cover every standard module.
            - In IDEs, typing `module.` shows autocomplete suggestions with docs.

            ```python
            import math
            [n for n in dir(math) if not n.startswith("_")]
            ```

            💡 Interview tip: saying you read the official docs signals that you can learn independently.
            """,
        ),
        iv(
            "intermediate",
            "How does Python find a module when you import it?",
            """
            Python searches the directories in **`sys.path`**, in order:

            1. the directory of the running script (or the current directory)
            2. directories in the `PYTHONPATH` environment variable
            3. the standard library directories
            4. `site-packages` (third-party packages)

            The first match wins. Before searching, Python checks **`sys.modules`**, the cache of already-imported modules, so a module's code runs only once per process.

            💡 Interview tip: mention the "file named random.py" shadowing bug; it's a practical consequence of this order.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `os` and `sys`?",
            """
            - **`os`** interacts with the **operating system**: files and folders (`listdir`, `makedirs`, `remove`), paths (`os.path`), environment variables (`os.environ`) and processes.
            - **`sys`** interacts with the **Python interpreter**: command-line arguments (`sys.argv`), the module search path (`sys.path`), loaded modules (`sys.modules`), standard streams (`sys.stdout`), the version (`sys.version_info`) and `sys.exit()`.

            A simple way to remember: `os` is the computer, `sys` is Python itself.

            💡 Interview tip: the one-liner "os is the computer, sys is Python" is memorable and accurate.
            """,
        ),
        iv(
            "intermediate",
            "What happens if a module is imported twice?",
            """
            The module's code runs only the **first** time. Python stores the module object in `sys.modules`, and later imports simply return that cached object, which is fast and keeps module-level state consistent.

            To force a re-run during development, use `importlib.reload(module)`. Be careful: objects created from the old version don't update automatically.

            💡 Interview tip: mentioning `importlib.reload` and its limitations shows practical debugging experience.
            """,
        ),
        iv(
            "intermediate",
            "What is a circular import and how do you fix it?",
            """
            A circular import happens when module A imports B while B imports A. One of them sees a **partially initialised** module, which leads to `ImportError` or `AttributeError`.

            Fixes:

            - move the shared code into a third module that both import
            - import inside the function that needs it (a lazy import)
            - use `import a` instead of `from a import x`, so the name is looked up later
            - rethink the design: circular dependencies often signal tangled responsibilities

            💡 Interview tip: lead with "restructure into a third module"; it's the cleanest, most professional fix.
            """,
        ),
        iv(
            "advanced",
            "What happens step by step when you run `import math`?",
            """
            1. Python checks `sys.modules`; if `math` is there, it reuses it.
            2. Otherwise, **finders** in `sys.meta_path` search for a module spec (built-in, frozen or on `sys.path`).
            3. A **loader** creates the module object and adds it to `sys.modules` (before running it, which is what makes circular imports possible).
            4. The module's code is executed (from cached `.pyc` bytecode when available), filling the module's namespace.
            5. The name `math` is bound in the importing namespace.

            The whole system is customisable through `importlib`.

            💡 Interview tip: mention that the module is added to `sys.modules` before its code runs; that detail explains circular-import behaviour.
            """,
        ),
        iv(
            "advanced",
            "What is `__all__` in a module?",
            """
            `__all__` is a list of strings defining the module's **public API** for wildcard imports:

            ```python
            # shapes.py
            __all__ = ["area", "perimeter"]
            def area(r): ...
            def perimeter(r): ...
            def _helper(): ...
            ```

            `from shapes import *` then imports only `area` and `perimeter`. Without `__all__`, a wildcard import brings in every name that doesn't start with an underscore. Documentation tools and linters also use it to decide what's public.

            💡 Interview tip: link `__all__` to API design; it shows you think about how others use your code.
            """,
        ),
    ],
    [
        prob(
            "mod-buses-needed",
            "Buses for a school trip",
            "easy",
            """
            Write `buses_needed(students, seats)` that returns how many buses are needed if each bus has `seats` seats. Use `math.ceil`.

            **Example:** `buses_needed(130, 40)` returns `4`.
            """,
            "buses_needed",
            '''
            import math


            def buses_needed(students, seats):
                """Return the number of buses needed (round up)."""
                return students // seats
            ''',
            [
                ("(130, 40)", "4"),
                ("(120, 40)", "3"),
                ("(0, 40)", "0"),
                ("(1, 50)", "1"),
                ("(1001, 1000)", "2"),
            ],
            [
                "`students / seats` gives a decimal such as 3.25.",
                "`math.ceil()` rounds up to the next whole number.",
            ],
            '''
            import math


            def buses_needed(students, seats):
                """Return the number of buses needed (round up)."""
                return math.ceil(students / seats)   # a partly full bus still counts
            ''',
        ),
        prob(
            "mod-days-until",
            "Days until an event",
            "medium",
            """
            Write `days_until(today, event)` where both arguments are strings like `"2026-03-10"`. Return the number of days from `today` to `event` (negative if the event has passed). Use `datetime.date.fromisoformat()`.

            **Example:** `days_until("2026-03-10", "2026-11-08")` returns `243`.
            """,
            "days_until",
            '''
            from datetime import date


            def days_until(today, event):
                """Return the number of days from today to event (ISO date strings)."""
                return 0
            ''',
            [
                ('("2026-03-10", "2026-11-08")', "243"),
                ('("2026-01-01", "2026-12-31")', "364"),
                ('("2026-05-05", "2026-05-05")', "0"),
                ('("2026-03-01", "2026-02-01")', "-28"),
                ('("2024-02-28", "2024-03-01")', "2"),
            ],
            [
                "`date.fromisoformat(\"2026-03-10\")` turns the text into a `date` object.",
                "Subtracting two dates gives a `timedelta`; its `.days` attribute is the answer.",
            ],
            '''
            from datetime import date


            def days_until(today, event):
                """Return the number of days from today to event (ISO date strings)."""
                start = date.fromisoformat(today)
                end = date.fromisoformat(event)
                return (end - start).days     # timedelta -> whole days
            ''',
        ),
        prob(
            "mod-lcm-list",
            "LCM of a list",
            "hard",
            """
            Write `lcm_of(numbers)` that returns the least common multiple of all the positive integers in the list, using `math.gcd` (not `math.lcm`). Use `lcm(a, b) = a * b // gcd(a, b)`. For an empty list return `1`.

            **Example:** `lcm_of([4, 6, 10])` returns `60`. Three buses leaving every 4, 6 and 10 minutes all leave together again after 60 minutes.
            """,
            "lcm_of",
            '''
            import math


            def lcm_of(numbers):
                """Return the LCM of the numbers (1 for an empty list)."""
                return 1
            ''',
            [
                ("([4, 6, 10],)", "60"),
                ("([3, 5],)", "15"),
                ("([],)", "1"),
                ("([7],)", "7"),
                ("([2, 3, 4, 5, 6, 7, 8, 9, 10],)", "2520"),
            ],
            [
                "Keep a running result starting at 1, and combine it with each number in turn.",
                "`result = result * n // math.gcd(result, n)` updates the LCM for each number.",
            ],
            '''
            import math


            def lcm_of(numbers):
                """Return the LCM of the numbers (1 for an empty list)."""
                result = 1
                for n in numbers:
                    result = result * n // math.gcd(result, n)   # lcm(result, n)
                return result
            ''',
        ),
    ],
    [
        "Getting NameError after importing? Ask me whether you need the module prefix.",
        "Is a standard module behaving strangely? Ask me to check whether one of your files shadows it.",
        "Not sure which module solves your task? Describe it and I'll suggest where to look.",
        "Ask me how to read a module's documentation with dir() and help().",
    ],
)
