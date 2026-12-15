"""Unit I, topic 1: Features of Python, setting up path, basic syntax."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        **Python** is a programming language that reads almost like English, which makes it the most popular first language in colleges and the go-to tool for data science, web apps and automation. In this topic you'll see what makes Python special, install it on Windows, and write your first lines with correct syntax.
        """,
        [
            sec(
                "Why Python? Its key features",
                """
                - **Interpreted**: Python runs your code line by line. There is no separate compile step, so you can try an idea and see the result immediately.
                - **Dynamically typed**: you never declare `int` or `string`. A variable gets its type from the value you give it, and it can hold a different type later.
                - **Portable**: the same `.py` file runs on Windows, Linux and macOS.
                - **Huge standard library**: modules for maths, dates, files, JSON and the internet come built in ("batteries included"), and more than 500,000 extra packages are on PyPI.
                - **Readable**: blocks are marked by **indentation**, not curly braces, so well-formatted code is the only kind that runs.
                - **Free and open source**, with a giant community, so every error you hit has already been answered online.
                """,
                """
                # Python                     # C / Java style
                if marks >= 35:              # if (marks >= 35) {
                    print("Pass")            #     printf("Pass");
                                             # }
                """,
            ),
            sec(
                "Installing Python and setting up PATH",
                """
                1. Download the latest Python 3 installer from **python.org/downloads** (Windows, 64-bit).
                2. On the first installer screen, tick **"Add python.exe to PATH"**. This one checkbox saves hours of confusion.
                3. Click **Install Now**, then open a new *Command Prompt* and type `python --version`.

                **PATH** is a list of folders Windows searches when you type a command. If Python's folder is not on PATH, Windows replies *"'python' is not recognized as an internal or external command"*. To fix it later, search Windows for *Edit the system environment variables* → *Environment Variables* → edit **Path** → add the Python folder (for example `C:\\Users\\you\\AppData\\Local\\Programs\\Python\\Python312`) and its `Scripts` subfolder. Close and reopen the terminal afterwards.
                """,
                """
                C:\\> python --version
                Python 3.12.6

                C:\\> where python
                C:\\Users\\you\\AppData\\Local\\Programs\\Python\\Python312\\python.exe
                """,
            ),
            sec(
                "REPL vs scripts",
                """
                There are two ways to run Python:

                - **The REPL** (Read-Eval-Print Loop): type `python` in a terminal and you get the `>>>` prompt. Each line runs as soon as you press Enter and the result is shown automatically. It is perfect for quick experiments, like a calculator. Type `exit()` to leave.
                - **A script**: save your code in a file such as `hello.py` and run it with `python hello.py`. Scripts are how real programs are written, because you can edit, save, share and re-run them.

                In the REPL, typing `2 + 3` shows `5` on its own. In a script nothing is shown unless you call `print()`. PyLearn's code boxes behave like scripts, so always use `print()` to see a result.
                """,
                """
                >>> 2 + 3          # REPL: result shown automatically
                5
                >>> exit()

                # hello.py (a script) needs print()
                print(2 + 3)
                """,
            ),
            sec(
                "Basic syntax: print(), comments and indentation",
                """
                - `print()` shows values. Separate several values with commas, and Python puts a space between them. `sep=` changes that separator.
                - A **comment** starts with `#`. Python ignores everything after it on that line. Use comments to explain *why*, not *what*.
                - **Indentation** marks a block. After a line ending in a colon (`:`), the next lines must be indented by the same amount, usually **4 spaces**. Mixing tabs and spaces, or indenting by accident, raises an `IndentationError`.
                - Statements normally end at the end of the line. No semicolons are needed.
                - Python is **case-sensitive**: `Print`, `PRINT` and `print` are different names, and only `print` exists.
                """,
                """
                # This is a comment
                print("Namaste", "Python")       # Namaste Python
                print("2026", "01", "26", sep="-")  # 2026-01-26

                if True:
                    print("indented = inside the block")
                """,
            ),
            sec(
                "Keywords and identifiers",
                """
                **Keywords** are words reserved by Python for its own grammar: `if`, `else`, `for`, `while`, `def`, `class`, `return`, `True`, `False`, `None` and others (35 in Python 3.12). You cannot use them as names.

                **Identifiers** are the names *you* choose for variables, functions and classes. The rules:
                - use letters, digits and underscores only,
                - don't start with a digit,
                - don't use a keyword,
                - remember that case matters (`marks` and `Marks` are different).

                By convention (PEP 8), variables and functions use `snake_case` like `total_marks`, and classes use `PascalCase` like `StudentRecord`. Good names make code self-explaining: `price_in_rupees` beats `p`.
                """,
                """
                total_marks = 450      # valid
                _count = 0             # valid
                student2 = "Ravi"      # valid
                # 2student = "Ravi"    # invalid: starts with a digit
                # class = "BCA"        # invalid: class is a keyword
                """,
            ),
        ],
        [
            "Python is interpreted, dynamically typed, portable, readable and comes with a huge standard library.",
            "Tick **Add python.exe to PATH** when installing, then check with `python --version`.",
            "The REPL (`>>>`) is for quick experiments; scripts (`.py` files) are for real programs.",
            "`print()` shows output; values separated by commas get a space between them.",
            "A `#` starts a comment that Python ignores.",
            "Indentation (4 spaces) defines blocks; a colon `:` starts a new block.",
            "Identifiers use letters, digits and `_`, can't start with a digit and can't be keywords.",
        ],
        [
            "Forgetting to tick *Add python.exe to PATH*, then getting *'python' is not recognized*.",
            "Typing `Print(\"hi\")`: Python is case-sensitive, so only `print` works.",
            "Indenting a line by accident, or mixing tabs and spaces, which raises `IndentationError`.",
            "Expecting a script to show `2 + 3` without `print()`; only the REPL echoes results.",
            "Naming a variable after a keyword such as `class`, `for` or `None`.",
        ],
    ),
    [
        ex(
            "Your first program",
            '''
            # print() shows text on the screen
            print("Namaste! Welcome to PyLearn.")
            print("Python is fun", "and easy")      # commas add a space
            print("Price:", 499, "rupees")           # numbers and text together
            print("2026", "01", "26", sep="-")       # sep changes the separator
            print()                                  # an empty line
            print("Done!")
            ''',
            """
            Each `print()` call writes one line. Values separated by commas are joined with a space, so `"Price:", 499, "rupees"` prints `Price: 499 rupees`. `sep="-"` swaps the space for a dash, which is handy for dates. An empty `print()` prints a blank line. The lines starting with `#` are comments and are ignored.
            """,
        ),
        ex(
            "Dynamic typing in action",
            '''
            score = 98                # Python sees a whole number
            print(score, type(score))

            score = 98.5              # same name, now a decimal
            print(score, type(score))

            score = "ninety-eight"    # and now text
            print(score, type(score))

            is_topper = True
            print(is_topper, type(is_topper))
            ''',
            """
            We never declare a type. Python looks at the value: `98` is an `int`, `98.5` is a `float`, text in quotes is a `str` and `True` is a `bool`. The same variable `score` can point to a different type later. That is what **dynamically typed** means. `type()` tells you what a value is right now.
            """,
        ),
        ex(
            "Indentation decides the block",
            '''
            marks = 72

            if marks >= 35:
                print("Result: Pass")         # inside the if-block
                print("Well done!")           # also inside
            print("Report printed.")          # outside: always runs

            if marks >= 90:
                print("Grade: O")             # skipped, condition is False
            print("End of report")
            ''',
            """
            The colon after `if marks >= 35` opens a block, and the two indented lines belong to it. `print("Report printed.")` is back at the left edge, so it runs no matter what. In the second `if`, the condition is `False`, so its indented line is skipped. Python uses indentation instead of braces, which is why it matters so much.
            """,
        ),
        ex(
            "Keywords and valid identifiers",
            '''
            import keyword

            print("Number of keywords:", len(keyword.kwlist))
            print("First five:", keyword.kwlist[:5])

            for word in ["class", "marks", "for", "total_marks"]:
                print(word, "-> keyword?", keyword.iskeyword(word))

            for name in ["total_marks", "2student", "_count", "price-in-rs"]:
                print(name, "-> valid identifier?", name.isidentifier())
            ''',
            """
            The built-in `keyword` module lists Python's reserved words: 35 in Python 3.12. `keyword.iskeyword()` checks one word. `str.isidentifier()` checks the naming rules: `2student` fails because it starts with a digit, and `price-in-rs` fails because `-` isn't allowed. A real name must pass `isidentifier()` *and* not be a keyword.
            """,
        ),
    ],
    [
        mcq(
            "Which feature means you don't have to declare a variable's type in Python?",
            ["Dynamic typing", "Compilation", "Indentation", "Portability"],
            "Dynamic typing",
            "Python decides the type from the value at run time, so `x = 5` makes an int without any declaration.",
        ),
        mcq(
            "You installed Python but typing `python` in Command Prompt says *'python' is not recognized*. What is the most likely cause?",
            ["Python's folder is not on PATH", "You need to restart the internet", "Python only works on Linux", "The file name is wrong"],
            "Python's folder is not on PATH",
            "Windows looks for commands in the folders listed in PATH. Reinstall with *Add python.exe to PATH* ticked, or add the folder manually.",
        ),
        mcq(
            "Which of these is a valid Python identifier?",
            ["total_marks", "2nd_rank", "class", "net-salary"],
            "total_marks",
            "`2nd_rank` starts with a digit, `class` is a keyword and `net-salary` contains a hyphen. Only `total_marks` follows every rule.",
        ),
        mcq(
            "What happens when you type `10 * 3` at the `>>>` prompt and press Enter?",
            ["30 is shown automatically", "Nothing is shown", "SyntaxError", "It asks you to save the file first"],
            "30 is shown automatically",
            "The REPL evaluates each expression and echoes its value. In a script you would need `print(10 * 3)`.",
        ),
        out(
            "What does this print?",
            '''
            print("Py", "Learn")
            print("Py", "Learn", sep="")
            ''',
            "The first call joins the values with the default space. `sep=\"\"` joins them with nothing, so you get `PyLearn`.",
        ),
        out(
            "What is printed?",
            '''
            x = 7
            # x = 100
            print(x * 2)
            ''',
            "The line `# x = 100` is a comment, so it never runs. `x` stays 7 and `7 * 2` is 14.",
        ),
        out(
            "What is the output?",
            '''
            value = 5
            print(type(value).__name__)
            value = "5"
            print(type(value).__name__)
            ''',
            "Dynamic typing: `5` is an `int`, but `\"5\"` in quotes is a `str`. `type(...).__name__` gives just the type's name.",
        ),
        fill(
            "Fill in the symbol that starts a comment in Python.",
            '''
            ____ This line is ignored by Python
            print("Hello")
            ''',
            "#",
            "Everything after `#` on a line is a comment and is skipped when the program runs.",
        ),
        fill(
            "Fill in the blank so the dates print as `26/01/2026`.",
            '''
            print("26", "01", "2026", sep=____)
            ''',
            '"/"',
            "`sep` sets the text placed between values. The default is a space; `sep=\"/\"` puts a slash between them.",
        ),
        fill(
            "Fill in the built-in function that tells you a value's data type.",
            '''
            price = 249.50
            print(____(price))
            ''',
            "type",
            "`type()` returns the class of a value, here `<class 'float'>`, because 249.50 has a decimal point.",
        ),
    ],
    [
        iv(
            "basic",
            "What are the key features of Python?",
            """
            - **Interpreted**: runs line by line, no compile step.
            - **Dynamically typed**: types are decided at run time.
            - **High-level and readable**: indentation-based blocks, English-like keywords.
            - **Portable**: the same code runs on Windows, Linux and macOS.
            - **Batteries included**: a large standard library, plus 500k+ packages on PyPI.
            - **Multi-paradigm**: supports procedural, object-oriented and functional styles.
            - **Free and open source**, with a huge community.

            💡 Interview tip: pick two features and give a one-line example of each instead of reciting a long list.
            """,
        ),
        iv(
            "basic",
            "Is Python compiled or interpreted?",
            """
            Both, in a way. When you run a `.py` file, CPython first **compiles** it to **bytecode** (the `.pyc` files you see in `__pycache__`), and then the **Python Virtual Machine interprets** that bytecode one instruction at a time. Because you never run a separate compile step and errors appear while the program runs, Python is called an **interpreted language**.

            💡 Interview tip: mentioning bytecode and `__pycache__` separates you from candidates who just say "interpreted".
            """,
        ),
        iv(
            "basic",
            "Why is indentation important in Python?",
            """
            In Python, indentation **is** the syntax for blocks. Languages such as C and Java use `{ }` to group statements; Python uses the indentation level after a colon. Wrong indentation either raises an `IndentationError` or, worse, silently changes the logic (for example a line that should run every loop iteration runs only once). PEP 8 recommends 4 spaces and no tabs.

            ```python
            if marks >= 35:
                print("Pass")   # inside the if
            print("Done")       # outside
            ```

            💡 Interview tip: add that this forced indentation is why Python code is so readable across teams.
            """,
        ),
        iv(
            "basic",
            "What is PATH and why do we add Python to it?",
            """
            **PATH** is an environment variable holding a list of folders. When you type a command like `python` or `pip`, the operating system searches those folders for a matching program. Adding Python's install folder (and its `Scripts` folder, where `pip` lives) to PATH lets you run Python from any terminal location. Without it you get *"'python' is not recognized as an internal or external command"*.

            💡 Interview tip: mention checking with `python --version` and `where python`; it shows you have actually debugged this.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between the REPL and running a script?",
            """
            The **REPL** (`>>>`) reads one statement, evaluates it, prints the result and loops. It is great for testing a small idea. A **script** is a `.py` file run with `python file.py`; it runs top to bottom and shows only what you `print()`.

            Key differences: the REPL echoes expression values automatically and forgets everything when closed, while scripts are saved, repeatable and can be imported as modules. Tools like IPython and Jupyter are enhanced REPLs.

            💡 Interview tip: say you prototype in the REPL or Jupyter and then move working code into a script with tests.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between a keyword and an identifier?",
            """
            A **keyword** is a reserved word that is part of Python's grammar, such as `if`, `for`, `def`, `class` or `None`. Its meaning is fixed and it cannot be used as a name. An **identifier** is a name chosen by the programmer for a variable, function, class or module. It must start with a letter or `_`, contain only letters, digits and `_`, and not be a keyword.

            ```python
            import keyword
            keyword.iskeyword("for")      # True
            "for_each".isidentifier()     # True
            ```

            💡 Interview tip: mention *soft keywords* like `match` and `case` (Python 3.10+); they are keywords only in certain positions.
            """,
        ),
        iv(
            "intermediate",
            "What is PEP 8 and why does it matter?",
            """
            **PEP 8** is Python's official style guide. It covers naming (`snake_case` for variables and functions, `PascalCase` for classes, `UPPER_CASE` for constants), 4-space indentation, a line length of about 79 characters, spacing around operators and how to order imports. Following it makes code look the same across a team, so reviews focus on logic rather than formatting. Tools like `flake8`, `pylint`, `black` and `ruff` check or apply it automatically.

            💡 Interview tip: naming a formatter you actually use (for example `black` or `ruff`) signals real project experience.
            """,
        ),
        iv(
            "intermediate",
            "What are comments and docstrings, and how are they different?",
            """
            A **comment** starts with `#` and is completely ignored by Python. It explains *why* the code does something. A **docstring** is a string literal placed as the first statement of a module, function or class. Python stores it in `__doc__`, so `help()` and IDEs can show it.

            ```python
            def area(r):
                \"\"\"Return the area of a circle of radius r.\"\"\"
                return 3.14159 * r * r   # pi rounded to 5 places
            ```

            💡 Interview tip: say comments are for maintainers and docstrings are documentation for users of your function.
            """,
        ),
        iv(
            "advanced",
            "What actually happens when you run `python hello.py`?",
            """
            1. The interpreter reads the source file and **tokenises and parses** it into an abstract syntax tree (syntax errors are caught here, before anything runs).
            2. The tree is **compiled to bytecode**. For imported modules the bytecode is cached as `.pyc` in `__pycache__`.
            3. The **Python Virtual Machine** executes the bytecode instruction by instruction, managing objects in memory with reference counting and a garbage collector.

            You can see the bytecode yourself with `import dis; dis.dis(func)`.

            💡 Interview tip: mention that CPython is just one implementation; PyPy (JIT-compiled), Jython and MicroPython also exist.
            """,
        ),
        iv(
            "advanced",
            "Python is called dynamically typed. Is it also strongly typed?",
            """
            Yes. **Dynamic** means types are checked at run time and a variable can be rebound to a value of another type. **Strong** means Python won't silently convert between unrelated types: `"5" + 3` raises a `TypeError` instead of giving `"53"` or `8`, as weaker languages like JavaScript do. You must convert explicitly with `int("5") + 3` or `"5" + str(3)`.

            Optional **type hints** (`def total(m: list[int]) -> int:`) add static checking with tools like mypy, without changing how the code runs.

            💡 Interview tip: the `"5" + 3` example is the fastest way to prove you understand "strong" versus "dynamic".
            """,
        ),
    ],
    [
        prob(
            "intro-welcome-message",
            "Welcome message",
            "easy",
            """
            Write a function `welcome(name)` that returns the string `"Namaste, <name>! Welcome to PyLearn."`.

            **Example:** `welcome("Asha")` returns `"Namaste, Asha! Welcome to PyLearn."`
            """,
            "welcome",
            '''
            def welcome(name):
                """Return a greeting for the given name."""
                return ""
            ''',
            [
                ('("Asha",)', "'Namaste, Asha! Welcome to PyLearn.'"),
                ('("Ravi Kumar",)', "'Namaste, Ravi Kumar! Welcome to PyLearn.'"),
                ('("",)', "'Namaste, ! Welcome to PyLearn.'"),
                ('("PRIYA",)', "'Namaste, PRIYA! Welcome to PyLearn.'"),
                ('("O\'Brien",)', "\"Namaste, O'Brien! Welcome to PyLearn.\""),
            ],
            [
                "Build the text with an f-string: `f\"Namaste, {name}! ...\"`.",
                "Return the string instead of printing it; the tests check the returned value.",
            ],
            '''
            def welcome(name):
                """Return a greeting for the given name."""
                # An f-string puts the value of name inside the text
                return f"Namaste, {name}! Welcome to PyLearn."
            ''',
        ),
        prob(
            "intro-describe-type",
            "Describe a value's type",
            "medium",
            """
            Write a function `describe(value)` that returns a sentence naming the value's type, using `type(value).__name__`:

            `"<value> is of type <type name>"`

            **Examples:**
            - `describe(42)` returns `"42 is of type int"`
            - `describe(3.5)` returns `"3.5 is of type float"`
            - `describe("hi")` returns `"hi is of type str"`
            """,
            "describe",
            '''
            def describe(value):
                """Return '<value> is of type <type name>'."""
                pass
            ''',
            [
                ("(42,)", "'42 is of type int'"),
                ('("hi",)', "'hi is of type str'"),
                ("(3.5,)", "'3.5 is of type float'"),
                ("(True,)", "'True is of type bool'"),
                ("(None,)", "'None is of type NoneType'"),
            ],
            [
                "`type(value)` gives the class; add `.__name__` to get just the name, such as `int`.",
                "An f-string turns any value into text: `f\"{value} is of type ...\"`.",
            ],
            '''
            def describe(value):
                """Return '<value> is of type <type name>'."""
                type_name = type(value).__name__   # e.g. "int", "str", "NoneType"
                return f"{value} is of type {type_name}"
            ''',
        ),
        prob(
            "intro-valid-variable-name",
            "Valid variable name checker",
            "hard",
            """
            Write a function `is_valid_name(name)` that returns `True` if `name` can be used as a Python variable name and `False` otherwise.

            A valid name:
            - follows the identifier rules (letters, digits, underscores; doesn't start with a digit; not empty), and
            - is **not** a keyword such as `for`, `class` or `None`.

            **Examples:** `is_valid_name("total_marks")` is `True`; `is_valid_name("2nd")` and `is_valid_name("class")` are `False`.
            """,
            "is_valid_name",
            '''
            import keyword


            def is_valid_name(name):
                """Return True if name is a usable Python variable name."""
                return True
            ''',
            [
                ('("total_marks",)', "True"),
                ('("class",)', "False"),
                ('("2nd_rank",)', "False"),
                ('("",)', "False"),
                ('("_hidden_value9",)', "True"),
            ],
            [
                "`str.isidentifier()` checks the naming rules, including the empty string.",
                "`keyword.iskeyword(name)` tells you if it's reserved; a valid name passes the first check and fails the second.",
            ],
            '''
            import keyword


            def is_valid_name(name):
                """Return True if name is a usable Python variable name."""
                # isidentifier() handles letters/digits/underscore and "doesn't start with a digit"
                # iskeyword() rules out reserved words like for, class, None
                return name.isidentifier() and not keyword.iskeyword(name)
            ''',
        ),
    ],
    [
        "Not sure why `python` isn't recognised? Ask me how to check your PATH step by step.",
        "Paste an IndentationError and I'll point you to the line whose spaces don't line up.",
        "Ask me to explain any feature of Python with a one-line example.",
        "Unsure if a name is allowed? Tell me the name and I'll walk you through the rules, not just the answer.",
    ],
)
