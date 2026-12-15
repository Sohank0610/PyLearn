"""Unit I, topic 10: Functions."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        A **function** is a named, reusable block of code that does one job: calculate GST, check a password, format a bill. You define it once with `def` and call it as often as you like. Functions make programs shorter, easier to test and easier to change, because each piece of logic lives in exactly one place.
        """,
        [
            sec(
                "Defining and calling functions",
                """
                Define a function with `def`, a name, parentheses and a colon, followed by an indented body:

                ```python
                def greet(name):
                    \"\"\"Return a greeting.\"\"\"
                    return f"Namaste, {name}!"
                ```

                Nothing runs when Python reads the `def`; it only remembers the function. The body runs when you **call** it: `greet("Asha")`.

                - The optional first-line string is a **docstring**, shown by `help(greet)`.
                - `return` sends a value back to the caller and ends the function immediately.
                - A function without `return` (or with a bare `return`) gives back `None`.

                **Parameters** are the names in the definition (`name`); **arguments** are the actual values you pass in a call (`"Asha"`).
                """,
                """
                def area_of_rectangle(length, width):   # parameters
                    \"\"\"Return the area of a rectangle.\"\"\"
                    return length * width

                result = area_of_rectangle(5, 3)        # arguments -> 15
                """,
            ),
            sec(
                "Default and keyword arguments",
                """
                **Default values** make parameters optional: `def bill(amount, gst=18):`. Calling `bill(1000)` uses 18, while `bill(1000, 5)` overrides it. Parameters with defaults must come **after** those without.

                **Keyword arguments** name the parameter in the call: `bill(gst=5, amount=1000)`. They make calls self-explanatory and let you skip to a later default. Positional arguments must come before keyword ones.

                Never use a **mutable** default such as `[]` or `{}`: the default is created once, when the function is defined, and shared by every call. Use `None` and create the list inside the function instead.
                """,
                """
                def bill(amount, gst=18, discount=0):
                    return amount * (100 + gst) / 100 - discount

                bill(1000)                  # 1180.0
                bill(1000, 5)               # 1050.0
                bill(1000, discount=100)    # 1080.0
                """,
            ),
            sec(
                "*args and **kwargs",
                """
                Sometimes you don't know how many arguments will be passed.

                - `*args` collects any number of extra **positional** arguments into a **tuple**. `def total(*marks):` accepts `total(70, 80)` or `total(55, 60, 75, 90)`.
                - `**kwargs` collects extra **keyword** arguments into a **dictionary**: `def profile(**info):` accepts `profile(name="Asha", city="Pune")`.

                The names `args` and `kwargs` are only a convention; the `*` and `**` do the work. The parameter order in a definition is: normal parameters, `*args`, keyword-only parameters, then `**kwargs`.

                The same stars **unpack** values in a call: `total(*[70, 80])` spreads a list into separate arguments, and `profile(**data)` spreads a dictionary into keyword arguments.
                """,
                """
                def total(*marks):
                    return sum(marks)          # marks is a tuple

                def profile(name, **info):
                    print(name, info)          # info is a dict

                total(70, 80, 90)              # 240
                profile("Asha", city="Pune", year=2)
                """,
            ),
            sec(
                "Scope: local and global variables",
                """
                A variable created **inside** a function is **local**. It exists only while that call runs and can't be seen outside. A variable created at the top level of the file is **global** and can be **read** inside functions.

                Python looks up names in **LEGB** order: Local → Enclosing function → Global → Built-in.

                Assigning to a name inside a function makes it local, even if a global with the same name exists. To change a global you need the `global` keyword, but that makes code harder to follow. It's better to pass values in as parameters and `return` the result. Functions that only depend on their inputs are easier to test and reuse.
                """,
                """
                rate = 18                 # global

                def gst(amount):
                    tax = amount * rate / 100   # tax is local, rate is read
                    return tax

                gst(500)                  # 90.0
                # print(tax)              -> NameError: tax is local
                """,
            ),
            sec(
                "Lambda, recursion and types of functions",
                """
                A **lambda** is a small, anonymous, one-expression function: `square = lambda x: x * x`. It's mostly used inline as a `key` for sorting or with `map()` and `filter()`: `sorted(students, key=lambda s: s[1])`.

                A **recursive** function calls itself on a smaller version of the problem. It needs a **base case** that stops the recursion:

                `factorial(n) = 1 if n <= 1 else n * factorial(n - 1)`

                Without a base case you get `RecursionError` (the default limit is about 1000 calls deep).

                **Types of functions:** **built-in** functions come with Python (`print`, `len`, `max`, `sorted`), **user-defined** functions are the ones you write with `def`, and **lambda** functions are anonymous one-liners. Functions are objects too: you can store them in variables and pass them to other functions.
                """,
                """
                square = lambda x: x * x
                square(6)                        # 36

                def factorial(n):
                    if n <= 1:                   # base case
                        return 1
                    return n * factorial(n - 1)  # recursive case

                factorial(5)                     # 120
                """,
            ),
        ],
        [
            "Define with `def name(params):` and call with `name(args)`.",
            "`return` sends back a value and ends the function; without it the result is `None`.",
            "Parameters are names in the definition; arguments are values in the call.",
            "Default values make parameters optional; keyword arguments name them in the call.",
            "`*args` collects extra positional arguments (tuple); `**kwargs` collects keyword ones (dict).",
            "Variables assigned inside a function are local; lookup follows LEGB.",
            "Recursion needs a base case; lambdas are one-expression anonymous functions.",
        ],
        [
            "Printing inside a function instead of returning, then getting `None` when using the result.",
            "Forgetting the parentheses: `total = calculate` stores the function itself instead of calling it.",
            "Using a mutable default like `def add(x, items=[]):`, which shares one list between calls.",
            "Expecting a variable created inside a function to exist outside it (`NameError`).",
            "Writing a recursive function without a base case, which ends in `RecursionError`.",
        ],
    ),
    [
        ex(
            "Defining, calling and returning",
            '''
            def gst_amount(price, rate):
                """Return the GST on a price for a given rate (%)."""
                return price * rate / 100

            def show_price(item, price):
                print(f"{item}: Rs {price}")      # prints, returns None

            tax = gst_amount(1200, 18)
            print("GST on Rs 1200 at 18%:", tax)
            print("Total:", 1200 + tax)

            result = show_price("Headphones", 1499)
            print("show_price returned:", result)
            print(gst_amount.__doc__)
            ''',
            """
            `gst_amount` **returns** a value, so we can store it and do more maths with it. `show_price` only **prints**; its return value is `None`, which is a classic beginner surprise. The docstring is stored in `__doc__`, which is what `help()` shows.
            """,
        ),
        ex(
            "Default and keyword arguments",
            '''
            def ticket_fare(distance_km, rate_per_km=1.5, ac=False, discount=0):
                fare = distance_km * rate_per_km
                if ac:
                    fare *= 2
                return round(fare - discount, 2)

            print("Sleeper, 400 km:", ticket_fare(400))
            print("AC, 400 km:", ticket_fare(400, ac=True))
            print("Custom rate:", ticket_fare(400, 2))
            print("Discounted AC:", ticket_fare(discount=100, distance_km=400, ac=True))
            ''',
            """
            Only `distance_km` is required; the others have defaults. Keyword arguments like `ac=True` let us change one option without listing the ones before it. In the last call every argument is named, so their order doesn't matter. Positional `2` in the third call fills `rate_per_km`.
            """,
        ),
        ex(
            "*args and **kwargs",
            '''
            def average(*marks):
                """Average of any number of marks."""
                print("marks received as:", marks)
                return sum(marks) / len(marks) if marks else 0

            def student_card(name, **details):
                print(f"Name: {name}")
                for key, value in details.items():
                    print(f"  {key}: {value}")

            print(average(70, 85, 90))
            print(average(*[60, 75]))           # unpack a list into arguments
            student_card("Meena", course="BCA", year=2, city="Chennai")
            ''',
            """
            `*marks` collects every positional argument into a tuple, so `average` works with 2, 3 or 30 marks. `*[60, 75]` in the call does the opposite: it spreads a list into separate arguments. `**details` gathers the keyword arguments into a dictionary, which we loop over with `items()`.
            """,
        ),
        ex(
            "Scope, lambda and recursion",
            '''
            discount_rate = 10                    # global

            def final_price(price):
                saving = price * discount_rate / 100   # local variable
                return price - saving

            print("Final price:", final_price(800))

            students = [("Asha", 88), ("Ravi", 95), ("Zoya", 79)]
            print("By marks:", sorted(students, key=lambda s: s[1], reverse=True))

            def factorial(n):
                if n <= 1:                        # base case
                    return 1
                return n * factorial(n - 1)

            print("5! =", factorial(5), "| 10! =", factorial(10))
            ''',
            """
            `final_price` can read the global `discount_rate`, but `saving` is local and disappears after the call. The lambda `lambda s: s[1]` tells `sorted` to compare students by their marks. `factorial` calls itself with `n - 1` until it reaches the base case `n <= 1`, then the results multiply back up: 5 × 4 × 3 × 2 × 1 = 120.
            """,
        ),
    ],
    [
        mcq(
            "What does a function return if it has no `return` statement?",
            ["None", "0", "An empty string", "It raises an error"],
            "None",
            "Every function returns something. Without an explicit `return`, Python returns `None`.",
        ),
        mcq(
            "In `def add(a, b):` and the call `add(2, 3)`, what are `a` and `b`?",
            ["Parameters", "Arguments", "Keywords", "Return values"],
            "Parameters",
            "Parameters are the names in the definition. The values 2 and 3 passed in the call are the arguments.",
        ),
        mcq(
            "Inside `def f(*args):`, what type is `args`?",
            ["tuple", "list", "dict", "set"],
            "tuple",
            "`*args` packs the extra positional arguments into a tuple. `**kwargs` would be a dict.",
        ),
        mcq(
            "Which definition is **invalid**?",
            ["def f(a=1, b):", "def f(a, b=1):", "def f(*args, **kwargs):", "def f(a, *args):"],
            "def f(a=1, b):",
            "A parameter without a default can't follow one with a default, so `def f(a=1, b):` is a SyntaxError.",
        ),
        out(
            "What is printed?",
            '''
            def power(base, exp=2):
                return base ** exp

            print(power(3), power(2, 5), power(exp=3, base=2))
            ''',
            "`power(3)` uses the default exp 2 (9), `power(2, 5)` is 32, and the keyword call is `2 ** 3`, which is 8.",
        ),
        out(
            "What is the output?",
            '''
            x = 5

            def change():
                x = 99
                return x

            print(change(), x)
            ''',
            "Assigning `x = 99` inside the function creates a new **local** `x`. The global `x` stays 5.",
        ),
        out(
            "What does this print?",
            '''
            def count_down(n):
                if n == 0:
                    return "Go!"
                return str(n) + " " + count_down(n - 1)

            print(count_down(3))
            ''',
            "Each call adds its number in front of the result of the smaller call: `3 2 1 Go!`, stopping at the base case `n == 0`.",
        ),
        fill(
            "Fill in the keyword that sends the result back to the caller.",
            '''
            def double(n):
                ____ n * 2

            print(double(21))
            ''',
            "return",
            "`return` ends the function and gives the value back, so `double(21)` evaluates to 42.",
        ),
        fill(
            "Fill in the parameter so the function accepts any number of keyword arguments.",
            '''
            def show(____):
                print(sorted(info.items()))

            show(city="Pune", age=20)
            ''',
            "**info",
            "`**info` collects keyword arguments into a dictionary named `info`.",
        ),
        fill(
            "Fill in the blank to sort the words by their length.",
            '''
            words = ["banana", "fig", "apple"]
            print(sorted(words, key=____))
            ''',
            "len",
            "Passing the built-in `len` as the `key` makes `sorted` compare words by their length: fig, apple, banana.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between parameters and arguments?",
            """
            **Parameters** are the variable names listed in a function's definition. **Arguments** are the actual values passed when the function is called.

            ```python
            def greet(name):      # name is a parameter
                return f"Hi {name}"

            greet("Asha")         # "Asha" is an argument
            ```

            Arguments can be **positional** (matched by order) or **keyword** (matched by name: `greet(name="Asha")`).

            💡 Interview tip: a two-line example like this answers it instantly and avoids confusion.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `return` and `print` in a function?",
            """
            `print` displays a value on the screen, and the function still returns `None`. `return` hands the value back to the caller, which can store it, test it or pass it on:

            ```python
            def a(): print(5)
            def b(): return 5
            x = a()   # shows 5, but x is None
            y = b()   # y is 5
            ```

            Functions that return values are reusable and testable; printing belongs at the edges of a program.

            💡 Interview tip: mention testability; returned values can be checked by tests, printed ones can't easily.
            """,
        ),
        iv(
            "basic",
            "What are *args and **kwargs?",
            """
            `*args` collects extra **positional** arguments into a **tuple**; `**kwargs` collects extra **keyword** arguments into a **dict**:

            ```python
            def demo(a, *args, **kwargs):
                print(a, args, kwargs)

            demo(1, 2, 3, x=4)   # 1 (2, 3) {'x': 4}
            ```

            They let a function accept a flexible number of inputs, which is common in wrappers and decorators. In a call, `*` and `**` unpack a list or dict into arguments.

            💡 Interview tip: say the names are conventions; the stars are what matter.
            """,
        ),
        iv(
            "basic",
            "What is a lambda function?",
            """
            A **lambda** is an anonymous function written as a single expression:

            ```python
            square = lambda x: x * x
            sorted(pairs, key=lambda p: p[1])
            ```

            It can take any number of parameters but only one expression, whose value is returned automatically. It can't contain statements like `if` blocks or loops (a conditional expression is fine). Use it for short throwaway functions, typically as a `key=` argument; use `def` for anything you'd want to name or test.

            💡 Interview tip: PEP 8 discourages assigning a lambda to a name; mentioning that shows good style awareness.
            """,
        ),
        iv(
            "intermediate",
            "Explain the LEGB rule.",
            """
            When Python meets a name, it searches four scopes in order:

            1. **Local**: inside the current function
            2. **Enclosing**: in any outer function (for nested functions)
            3. **Global**: at the top level of the module
            4. **Built-in**: names like `len` and `print`

            The first match wins. Assigning to a name makes it local unless you declare it `global` (module level) or `nonlocal` (enclosing function).

            ```python
            x = "global"
            def outer():
                x = "enclosing"
                def inner():
                    return x      # 'enclosing'
                return inner()
            ```

            💡 Interview tip: explain `nonlocal` too; it's the part most candidates forget.
            """,
        ),
        iv(
            "intermediate",
            "Is Python pass-by-value or pass-by-reference?",
            """
            Neither, exactly. Python is **pass-by-object-reference** (sometimes called "call by sharing"): the function receives a reference to the same object.

            - If the object is **mutable** and the function changes it (`lst.append(4)`), the caller sees the change.
            - If the function **reassigns** the parameter (`lst = [9]`), only the local name changes; the caller's object is untouched.
            - Immutable objects (ints, strings, tuples) can't be changed, so they behave as if passed by value.

            💡 Interview tip: give both the `append` and the reassignment example; together they settle the question.
            """,
        ),
        iv(
            "intermediate",
            "What is recursion? What are its pros and cons?",
            """
            Recursion is when a function calls itself to solve smaller sub-problems, stopping at a **base case**.

            ```python
            def fact(n):
                return 1 if n <= 1 else n * fact(n - 1)
            ```

            **Pros:** elegant for naturally recursive problems such as trees, folders and divide-and-conquer.
            **Cons:** each call uses stack memory, Python's default depth limit is about 1000 (`RecursionError`), and Python doesn't optimise tail calls, so loops are often faster.

            💡 Interview tip: mention `functools.lru_cache` for recursive functions with repeated work, like Fibonacci.
            """,
        ),
        iv(
            "intermediate",
            "What are keyword-only and positional-only parameters?",
            """
            - Parameters after a bare `*` (or after `*args`) are **keyword-only**: they must be passed by name.
            - Parameters before a `/` (Python 3.8+) are **positional-only**: they can't be passed by name.

            ```python
            def transfer(amount, /, *, to, note=""):
                ...

            transfer(500, to="Asha")      # OK
            transfer(amount=500, to="A")  # TypeError
            ```

            Keyword-only parameters make calls with many options readable and safe from argument-order mistakes.

            💡 Interview tip: name a real example; `sorted(items, *, key, reverse)` uses keyword-only parameters.
            """,
        ),
        iv(
            "advanced",
            "What are first-class functions and higher-order functions?",
            """
            Python functions are **first-class objects**: you can assign them to variables, store them in lists or dicts, pass them as arguments and return them from other functions. A **higher-order function** takes or returns a function:

            ```python
            def apply(func, values):
                return [func(v) for v in values]

            apply(abs, [-2, 3])   # [2, 3]
            ```

            Built-ins like `map`, `filter`, `sorted(key=...)` and `max(key=...)` are higher-order functions, and decorators are built on the same idea.

            💡 Interview tip: link this to decorators; it's a natural bridge to an advanced follow-up.
            """,
        ),
        iv(
            "advanced",
            "What is a closure?",
            """
            A **closure** is an inner function that remembers variables from its enclosing function, even after the outer function has returned:

            ```python
            def make_multiplier(n):
                def multiply(x):
                    return x * n     # n is remembered
                return multiply

            triple = make_multiplier(3)
            triple(10)   # 30
            ```

            The captured variables live in `triple.__closure__`. Closures are used for function factories, callbacks and decorators. Use `nonlocal` if the inner function needs to change the captured variable.

            💡 Interview tip: mention the late-binding gotcha with lambdas inside loops; it's a classic follow-up question.
            """,
        ),
    ],
    [
        prob(
            "func-celsius",
            "Celsius to Fahrenheit",
            "easy",
            """
            Write `to_fahrenheit(celsius)` that converts a temperature using `F = C × 9 / 5 + 32`, rounded to 1 decimal place.

            **Example:** `to_fahrenheit(37)` returns `98.6`.
            """,
            "to_fahrenheit",
            '''
            def to_fahrenheit(celsius):
                """Return the temperature in Fahrenheit, rounded to 1 place."""
                return celsius
            ''',
            [
                ("(37,)", "98.6"),
                ("(100,)", "212.0"),
                ("(0,)", "32.0"),
                ("(-40,)", "-40.0"),
                ("(21.5,)", "70.7"),
            ],
            [
                "Translate the formula directly: `celsius * 9 / 5 + 32`.",
                "Wrap it in `round(..., 1)` and `return` the result.",
            ],
            '''
            def to_fahrenheit(celsius):
                """Return the temperature in Fahrenheit, rounded to 1 place."""
                return round(celsius * 9 / 5 + 32, 1)
            ''',
        ),
        prob(
            "func-average-args",
            "Average of any number of marks",
            "medium",
            """
            Write `average(*marks, decimals=2)` that returns the average of any number of marks, rounded to `decimals` places. With no marks, return `0`.

            **Examples:**
            - `average(70, 80, 95)` returns `81.67`
            - `average(70, 81, decimals=0)` returns `76.0`
            """,
            "average",
            '''
            def average(*marks, decimals=2):
                """Return the average of the marks, rounded to `decimals` places."""
                return 0
            ''',
            [
                ("(70, 80, 95)", "81.67"),
                ("(50,)", "50.0"),
                ("()", "0"),
                ("(1, 2)", "1.5"),
                ("(33, 34, 35, 36)", "34.5"),
            ],
            [
                "`marks` is a tuple, so `sum(marks)` and `len(marks)` work on it.",
                "Check `if not marks:` first to avoid dividing by zero.",
            ],
            '''
            def average(*marks, decimals=2):
                """Return the average of the marks, rounded to `decimals` places."""
                if not marks:                # no arguments at all
                    return 0
                return round(sum(marks) / len(marks), decimals)
            ''',
        ),
        prob(
            "func-power-recursive",
            "Recursive power",
            "hard",
            """
            Write a **recursive** function `power(base, exp)` that returns `base ** exp` for a whole number `exp >= 0`, **without** using `**` or `pow()`. Make it efficient: use the fact that `base^exp = (base^(exp/2))^2` when `exp` is even.

            **Examples:** `power(2, 10)` returns `1024`; `power(5, 0)` returns `1`.
            """,
            "power",
            '''
            def power(base, exp):
                """Return base raised to exp (exp >= 0) using recursion."""
                return base
            ''',
            [
                ("(2, 10)", "1024"),
                ("(3, 4)", "81"),
                ("(5, 0)", "1"),
                ("(-2, 3)", "-8"),
                ("(2, 200)", "1606938044258990275541962092341162602522202993782792835301376"),
            ],
            [
                "Base case: `exp == 0` returns 1.",
                "Compute `half = power(base, exp // 2)` once; return `half * half`, times one extra `base` when `exp` is odd.",
            ],
            '''
            def power(base, exp):
                """Return base raised to exp (exp >= 0) using recursion."""
                if exp == 0:                     # base case
                    return 1
                half = power(base, exp // 2)     # solve a problem half the size
                if exp % 2 == 0:
                    return half * half
                return half * half * base        # odd exponent: one extra base
            ''',
        ),
    ],
    [
        "Getting None from your function? Ask me whether you printed instead of returning.",
        "Confused about where a variable is visible? Show me the code and I'll walk you through LEGB.",
        "Recursion running forever? Ask me to help you spot the missing base case.",
        "Not sure when to use *args or **kwargs? Describe your function and I'll hint which fits.",
    ],
)
