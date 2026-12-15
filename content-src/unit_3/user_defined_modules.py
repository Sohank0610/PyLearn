"""Unit III, topic 18: User-defined functions and module structure."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    3,
    theory(
        """
        As programs grow, one giant file becomes impossible to manage. A **user-defined module** is simply your own `.py` file of functions, classes and constants that other files can `import`, exactly like `math`. Splitting code into modules keeps each file focused, lets you reuse code across projects and makes teamwork easier.
        """,
        [
            sec(
                "Writing your own module",
                """
                Any `.py` file is a module. Save this as `mymath.py`:

                ```python
                PI = 3.14159

                def area_circle(r):
                    return PI * r * r
                ```

                In another file **in the same folder**, write `import mymath` and use `mymath.area_circle(2)`. The module's name is the file name without `.py`, so it must be a valid identifier: `my_math.py` is fine, but `my-math.py` or `2math.py` can't be imported.

                **In PyLearn's browser editor** there is no folder on your computer, so the examples write the module file into Python's **virtual file system** first (using `tempfile`), add that folder to `sys.path`, and then import it. On your PC you'd simply save the file next to your script.
                """,
                """
                # mymath.py
                PI = 3.14159

                def area_circle(r):
                    return PI * r * r

                # main.py (same folder)
                import mymath
                print(mymath.area_circle(2))
                """,
            ),
            sec(
                "Importing your module",
                """
                Every import style from built-in modules works for your own:

                - `import mymath` → `mymath.area_circle(2)`
                - `from mymath import area_circle, PI` → `area_circle(2)`
                - `import mymath as mm` → `mm.area_circle(2)`

                When you import a module, Python **runs the whole file once**, top to bottom, creating its functions and variables. A `print()` at the top level of the module therefore prints during the import, which is usually unwanted. Later imports reuse the cached module from `sys.modules` and don't run the file again.

                Python finds your module through `sys.path`, whose first entry is the folder of the script you're running. That's why the two files must be in the same folder, or the module's folder must be added to `sys.path`.
                """,
                """
                import mymath
                from mymath import area_circle, PI
                import mymath as mm

                mymath.PI == PI == mm.PI      # True: the same module object
                """,
            ),
            sec(
                "if __name__ == \"__main__\":",
                """
                Every module has a built-in variable `__name__`:

                - when the file is **run directly** (`python mymath.py`), `__name__` is `"__main__"`
                - when the file is **imported**, `__name__` is the module's name, `"mymath"`

                So code placed under `if __name__ == "__main__":` runs only when the file is executed as a program, not when it's imported. Use this **main guard** for quick tests, demos or a command-line interface:

                ```python
                if __name__ == "__main__":
                    print(area_circle(1))   # runs only with: python mymath.py
                ```

                Without the guard, everyone who imports your module would see those test prints run.
                """,
                """
                def area_circle(r):
                    return 3.14159 * r * r

                if __name__ == "__main__":       # only when run directly
                    print("Self-test:", area_circle(1))
                """,
                """
                flowchart TD
                    A[Python loads mymath.py] --> B{How was it started?}
                    B -- python mymath.py --> C[__name__ is __main__]
                    C --> D[Main guard block runs]
                    B -- import mymath --> E[__name__ is mymath]
                    E --> F[Main guard block skipped]
                """,
            ),
            sec(
                "A well-structured module",
                """
                Professional modules follow a standard layout, top to bottom:

                1. **Module docstring**: one line (or a few) explaining what the module is for. It becomes `module.__doc__`.
                2. **Imports**: standard library first, then third-party, then your own modules.
                3. **Constants** in `UPPER_CASE`: `GST_RATE = 18`.
                4. **Functions and classes**, each with its own docstring.
                5. **The main guard** with any demo or test code.

                Keep one clear responsibility per module (`billing.py`, `validators.py`), and prefix internal helpers with `_` to signal "not part of the public API". You can also list the public names in `__all__`, which controls what `from module import *` brings in.
                """,
                """
                \"\"\"GST helpers for Indian invoices.\"\"\"
                import math

                GST_RATE = 18

                def gst(amount):
                    \"\"\"Return GST on amount.\"\"\"
                    return round(amount * GST_RATE / 100, 2)

                if __name__ == "__main__":
                    print(gst(1000))
                """,
            ),
        ],
        [
            "Any `.py` file is a module; its name is the file name without `.py`.",
            "Import your module like a built-in one: `import mymath`, `from mymath import f`, `import mymath as mm`.",
            "Importing runs the module's top-level code once; later imports reuse the cached module.",
            "Python finds your module through `sys.path`, which starts with the script's folder.",
            "`__name__` is `\"__main__\"` when a file is run directly and the module name when it's imported.",
            "Put demo and test code under `if __name__ == \"__main__\":`.",
            "Structure: docstring, imports, constants, functions/classes, main guard.",
        ],
        [
            "Naming the module with a hyphen or a starting digit (`my-math.py`), so it can't be imported.",
            "Putting `print()` calls at the module's top level, so they run whenever someone imports it.",
            "Saving the module in a different folder from the script, which raises `ModuleNotFoundError`.",
            "Naming your module after a standard one (`math.py`), which hides the real module.",
            "Expecting changes in the module to appear in an already-running program without restarting or `importlib.reload()`.",
        ],
    ),
    [
        ex(
            "Create and import your own module",
            '''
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
            ''',
            """
            The first part only exists because the browser has no project folder: it writes `mymath.py` to a temporary folder and puts that folder on `sys.path`. From `import mymath` onwards it's exactly what you'd write on your PC with `mymath.py` saved next to your script. The module's functions are then used with the `mymath.` prefix.
            """,
        ),
        ex(
            "Three ways to import your module",
            '''
            import os, sys, tempfile

            source = """
            \\"\\"\\"Converters for Indian units.\\"\\"\\"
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
            ''',
            """
            The module starts with a docstring (stored in `units.__doc__`), a constant and two functions. We import it three ways: the whole module, a single function, and with the alias `u`; all three refer to the same module object. `dir(units)` lists the names it defines.
            """,
        ),
        ex(
            "The main guard: imported vs run directly",
            '''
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
            ''',
            """
            When imported, `__name__` is `"greeter"`, so the top-level print runs but the main-guard block is skipped. `runpy.run_path(..., run_name="__main__")` runs the file the way `python greeter.py` would, so now `__name__` is `"__main__"` and the self-test runs too.
            """,
        ),
        ex(
            "A well-structured module",
            '''
            import os, sys, tempfile

            source = """
            \\"\\"\\"Billing helpers: GST on invoices.\\"\\"\\"
            import math

            GST_RATE = 18          # percent (a constant)

            def gst(amount):
                \\"\\"\\"Return the GST on an amount, rounded up to the rupee.\\"\\"\\"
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
            ''',
            """
            `billing` follows the standard layout: module docstring, imports, a constant (`GST_RATE`), a documented function and a main guard. Because we import it, the main-guard demo doesn't run. Each docstring is available as `__doc__`, which is what `help()` shows.
            """,
        ),
    ],
    [
        mcq(
            "You saved `calc.py` with a function `add`. In `main.py` (same folder), which line uses it correctly after `import calc`?",
            ["calc.add(2, 3)", "add(2, 3)", "calc->add(2, 3)", "import.add(2, 3)"],
            "calc.add(2, 3)",
            "After `import calc`, the module's names are reached through the `calc.` prefix. Plain `add(2, 3)` needs `from calc import add`.",
        ),
        mcq(
            "What is `__name__` inside a module when it is imported?",
            ["The module's own name", "\"__main__\"", "None", "The name of the importing file"],
            "The module's own name",
            "Imported modules get their file name (without `.py`) as `__name__`. Only the file you run directly gets `\"__main__\"`.",
        ),
        mcq(
            "Which file name can **not** be imported with a plain `import` statement?",
            ["my-utils.py", "my_utils.py", "utils2.py", "_helpers.py"],
            "my-utils.py",
            "Module names must be valid identifiers. A hyphen isn't allowed, so `import my-utils` is a syntax error.",
        ),
        mcq(
            "Why put test code under `if __name__ == \"__main__\":`?",
            [
                "So it runs only when the file is executed directly, not when imported",
                "To make the module run faster",
                "Because Python requires it in every file",
                "To hide the code from other programmers",
            ],
            "So it runs only when the file is executed directly, not when imported",
            "The guard is False on import, so people who import your module don't see your demo or test output.",
        ),
        out(
            "What is printed when this file is run directly?",
            '''
            def double(n):
                return n * 2

            if __name__ == "__main__":
                print("direct", double(21))
            else:
                print("imported")
            ''',
            "Running a file directly sets `__name__` to `\"__main__\"`, so the first branch runs.",
        ),
        out(
            "What is the output?",
            '''
            import sys
            import math
            import math as m
            print(m is math, "math" in sys.modules)
            ''',
            "Both names refer to the single cached module object, and the module is stored in `sys.modules` after the first import.",
        ),
        out(
            "What does this print?",
            '''
            import types
            mod = types.ModuleType("shop", "Shop helpers.")
            exec("TAX = 5\\ndef price(p):\\n    return p + p * TAX // 100", mod.__dict__)
            print(mod.__name__, mod.__doc__, mod.price(200))
            ''',
            "`ModuleType` builds a module object in memory, the same kind of object `import` creates. Its code defines `price`, and `200 + 200 * 5 // 100` is 210.",
        ),
        fill(
            "Fill in the value `__name__` has when a file is run directly.",
            '''
            if __name__ == ____:
                print("Running as a program")
            ''',
            '"__main__"',
            "A file executed directly (for example `python app.py`) has `__name__` set to the string `\"__main__\"`.",
        ),
        fill(
            "Fill in the keyword so `area` can be called without the module prefix.",
            '''
            import math
            ____ math import sqrt
            print(sqrt(49))
            ''',
            "from",
            "`from module import name` copies the name into your program, so `sqrt` works directly.",
        ),
        fill(
            "Fill in the list that tells Python where to search for modules.",
            '''
            import sys
            print(isinstance(sys.____, list))
            ''',
            "path",
            "`sys.path` is the list of folders Python searches, in order, when you import a module.",
        ),
    ],
    [
        iv(
            "basic",
            "How do you create and use your own module?",
            """
            1. Write functions, classes or constants in a `.py` file, such as `mymath.py`.
            2. In another file in the **same folder**, `import mymath` (no `.py`).
            3. Use its contents: `mymath.area_circle(2)`, or `from mymath import area_circle`.

            The file name must be a valid identifier and shouldn't clash with standard modules. Python finds it through `sys.path`, which starts with the running script's folder.

            💡 Interview tip: mention the naming rules and the shadowing risk; they're the usual follow-up questions.
            """,
        ),
        iv(
            "basic",
            "What does `if __name__ == \"__main__\":` do?",
            """
            Each module has a `__name__` variable. It's `"__main__"` when the file is **run directly** and the module's name when it's **imported**. The guard therefore runs a block only when the file is executed as a program:

            ```python
            def add(a, b):
                return a + b

            if __name__ == "__main__":
                print(add(2, 3))   # not run on import
            ```

            It lets one file work both as a reusable module and as a runnable script with a demo or tests.

            💡 Interview tip: describe it as "a file that's both a module and a script"; it's a clear, memorable framing.
            """,
        ),
        iv(
            "basic",
            "What is the difference between a module and a script?",
            """
            Technically they're both `.py` files; the difference is **how they're used**:

            - A **script** is run directly (`python report.py`) to do a job. Its `__name__` is `"__main__"`.
            - A **module** is imported by other code to reuse its functions and classes.

            One file can be both, thanks to the main guard. Good modules avoid doing work at import time (no top-level prints, network calls or file writes).

            💡 Interview tip: "avoid side effects at import time" is a principle senior engineers care about.
            """,
        ),
        iv(
            "basic",
            "What is a module docstring?",
            """
            A module docstring is a string literal written as the **first statement** in a `.py` file. It describes the module's purpose and is stored in `module.__doc__`, so `help(module)` and IDEs can display it:

            ```python
            \"\"\"Billing helpers: GST and invoice totals.\"\"\"
            GST_RATE = 18
            ```

            Functions and classes have their own docstrings in the same way. Good docstrings explain what the module provides and how to use it, not every implementation detail.

            💡 Interview tip: mention that docstrings power `help()` and tools like Sphinx; it links style to tooling.
            """,
        ),
        iv(
            "intermediate",
            "Why doesn't a module's code run again on a second import?",
            """
            Python caches imported modules in **`sys.modules`**. The first `import` runs the file and stores the module object; later imports, from anywhere in the program, just return the cached object. This makes imports fast and ensures module-level state (such as constants and singletons) is shared.

            During development, `importlib.reload(module)` re-executes the file, but objects created from the old version keep their old classes and functions.

            💡 Interview tip: explain the `reload` caveat; it shows real debugging experience.
            """,
        ),
        iv(
            "intermediate",
            "How do you hide internal functions in a module?",
            """
            Python has no truly private module members, but there are conventions:

            - Prefix internal names with an **underscore**: `_helper()`. `from module import *` skips them, and readers know they're not public.
            - Define **`__all__`** listing the public names.
            - Keep internals in a separate submodule such as `_internal.py`.

            Anyone can still import `_helper` explicitly; the underscore is a signal, not a lock.

            💡 Interview tip: say "Python trusts developers; the underscore communicates intent"; that's the idiomatic answer.
            """,
        ),
        iv(
            "intermediate",
            "Why do you get `ModuleNotFoundError` for your own module, and how do you fix it?",
            """
            Python couldn't find the file in any folder on `sys.path`. Common causes:

            - the module isn't in the same folder as the script you're running
            - you're running Python from a different working directory or with a different interpreter (virtual environment)
            - a typo in the name, or a hyphen in the file name

            Fixes: move the file next to the script, run the script from its own folder, turn your code into a package and install it in editable mode (`pip install -e .`), or (as a last resort) append the folder to `sys.path`.

            💡 Interview tip: suggesting `pip install -e .` instead of hacking `sys.path` shows professional habits.
            """,
        ),
        iv(
            "intermediate",
            "What is the recommended order of sections in a Python module?",
            """
            Following PEP 8 and common practice:

            1. Shebang and encoding line (only for executable scripts)
            2. Module docstring
            3. `from __future__` imports
            4. Imports: standard library, third-party, then local (each group separated by a blank line)
            5. `__all__` and module-level constants (`UPPER_CASE`)
            6. Classes and functions
            7. `if __name__ == "__main__":` block

            Tools like `isort` and `ruff` arrange the imports automatically.

            💡 Interview tip: mentioning `isort` or `ruff` shows you use tooling rather than formatting by hand.
            """,
        ),
        iv(
            "advanced",
            "What actually is a module object?",
            """
            Importing a file creates an object of type **`types.ModuleType`**. Its attributes are simply the global variables of the module's code, stored in `module.__dict__`. Special attributes include `__name__`, `__doc__`, `__file__`, `__package__` and `__spec__` (how it was found and loaded).

            ```python
            import types
            m = types.ModuleType("demo")
            exec("x = 42", m.__dict__)
            m.x   # 42
            ```

            This is essentially what the import system does after locating the file: create a module, execute the code in its namespace and store it in `sys.modules`.

            💡 Interview tip: showing that a module is "just an object with a namespace" demystifies imports.
            """,
        ),
        iv(
            "advanced",
            "How can a module define behaviour for missing attributes?",
            """
            Since Python 3.7 (PEP 562), a module can define a module-level **`__getattr__(name)`** function, called when an attribute isn't found, and `__dir__()` to customise `dir()`:

            ```python
            # config.py
            def __getattr__(name):
                if name == "OLD_RATE":
                    import warnings
                    warnings.warn("OLD_RATE is deprecated", DeprecationWarning)
                    return 18
                raise AttributeError(name)
            ```

            It's used for deprecation warnings and for **lazy loading** heavy submodules only when they're first accessed.

            💡 Interview tip: the deprecation use case shows you think about maintaining libraries for other users.
            """,
        ),
    ],
    [
        prob(
            "mod-make-module",
            "Build a module in memory",
            "easy",
            """
            Write `module_area(r)` that creates a module object named `"shapes"` using `types.ModuleType`, runs this code inside it with `exec(code, module.__dict__)`:

            ```python
            PI = 3.14159
            def area(r):
                return round(PI * r * r, 2)
            ```

            and returns `module.area(r)`.

            **Example:** `module_area(2)` returns `12.57`.
            """,
            "module_area",
            '''
            import types

            CODE = "PI = 3.14159\\ndef area(r):\\n    return round(PI * r * r, 2)\\n"


            def module_area(r):
                """Create a 'shapes' module from CODE and return shapes.area(r)."""
                return 0
            ''',
            [
                ("(2,)", "12.57"),
                ("(1,)", "3.14"),
                ("(0,)", "0.0"),
                ("(10,)", "314.16"),
                ("(0.5,)", "0.79"),
            ],
            [
                "`module = types.ModuleType(\"shapes\")` creates an empty module object.",
                "`exec(CODE, module.__dict__)` runs the code with the module's namespace as its globals; then call `module.area(r)`.",
            ],
            '''
            import types

            CODE = "PI = 3.14159\\ndef area(r):\\n    return round(PI * r * r, 2)\\n"


            def module_area(r):
                """Create a 'shapes' module from CODE and return shapes.area(r)."""
                module = types.ModuleType("shapes")     # what import creates for a file
                exec(CODE, module.__dict__)             # run the module's code in its namespace
                return module.area(r)
            ''',
        ),
        prob(
            "mod-public-names",
            "List a module's public names",
            "medium",
            """
            Write `public_names(code)` that builds a module named `"m"` from the source `code` and returns a **sorted** list of its public names: names that don't start with `_` (this also removes `__builtins__`, `__name__` and so on).

            **Example:** for `"x = 1\\n_secret = 2\\ndef f(): pass"`, return `["f", "x"]`.
            """,
            "public_names",
            '''
            import types


            def public_names(code):
                """Return the sorted public names defined by the module source code."""
                return []
            ''',
            [
                ('("x = 1\\n_secret = 2\\ndef f(): pass",)', "['f', 'x']"),
                ('("RATE = 18\\nclass Bill: pass",)', "['Bill', 'RATE']"),
                ('("",)', "[]"),
                ('("_a = 1\\n_b = 2",)', "[]"),
                ('("import math\\nz = math.pi",)', "['math', 'z']"),
            ],
            [
                "Create the module with `types.ModuleType(\"m\")` and run the code with `exec(code, module.__dict__)`.",
                "Filter `vars(module)` (or `dir(module)`) to names where `not name.startswith(\"_\")`, then sort.",
            ],
            '''
            import types


            def public_names(code):
                """Return the sorted public names defined by the module source code."""
                module = types.ModuleType("m")
                exec(code, module.__dict__)
                return sorted(name for name in vars(module) if not name.startswith("_"))
            ''',
        ),
        prob(
            "mod-main-guard",
            "Imported or run directly?",
            "hard",
            """
            Write `run_module(code, as_main)` that executes the module source `code` in a fresh namespace whose `__name__` is `"__main__"` if `as_main` is `True`, or `"tool"` otherwise. Capture everything the code prints and return it as a list of lines.

            Use `exec` with a dictionary such as `{"__name__": ...}` and `contextlib.redirect_stdout` with an `io.StringIO` buffer.

            **Example:** for code `'print("load")\\nif __name__ == "__main__":\\n    print("demo")'`, `run_module(code, True)` returns `["load", "demo"]`, and `run_module(code, False)` returns `["load"]`.
            """,
            "run_module",
            '''
            import contextlib
            import io


            def run_module(code, as_main):
                """Run code with __name__ set as if run directly or imported; return printed lines."""
                return []
            ''',
            [
                ("('print(\"load\")\\nif __name__ == \"__main__\":\\n    print(\"demo\")', True)", "['load', 'demo']"),
                ("('print(\"load\")\\nif __name__ == \"__main__\":\\n    print(\"demo\")', False)", "['load']"),
                ("('', True)", "[]"),
                ("('print(__name__)', False)", "['tool']"),
                ("('def f():\\n    return 7\\nif __name__ == \"__main__\":\\n    print(f() * 6)\\nprint(\"end\")', True)", "['42', 'end']"),
            ],
            [
                "Build the namespace: `{\"__name__\": \"__main__\" if as_main else \"tool\"}` and pass it to `exec`.",
                "Wrap the `exec` in `with contextlib.redirect_stdout(buffer):`, then return `buffer.getvalue().splitlines()`.",
            ],
            '''
            import contextlib
            import io


            def run_module(code, as_main):
                """Run code with __name__ set as if run directly or imported; return printed lines."""
                namespace = {"__name__": "__main__" if as_main else "tool"}
                buffer = io.StringIO()
                with contextlib.redirect_stdout(buffer):     # capture print() output
                    exec(code, namespace)
                return buffer.getvalue().splitlines()
            ''',
        ),
    ],
    [
        "Getting ModuleNotFoundError for your own file? Ask me to check its folder and name.",
        "Test prints appearing on import? Ask me how the main guard fixes that.",
        "Not sure how to split your code into modules? Describe your program and I'll suggest a layout.",
        "Ask me what `__name__` will be in a given situation; I'll help you reason it out.",
    ],
)
