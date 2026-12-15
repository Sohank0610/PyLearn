"""Unit I, topic 2: Variables, data types, operators."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        A **variable** is a name that points to a value stored in memory, such as a price, a roll number or a student's name. Every value has a **data type** that decides what you can do with it, and **operators** like `+`, `//` and `==` let you calculate and compare. Together they are the alphabet of every Python program.
        """,
        [
            sec(
                "Variables and naming",
                """
                You create a variable simply by assigning a value with `=`. There's no `int x;` declaration as in C. The name on the left now **refers to** the value on the right, and you can reassign it any time.

                - Python reads `=` as "store", not "equals". `count = count + 1` means "take the old count, add 1, store it back".
                - You can assign several names at once: `a, b = 10, 20`, or give one value to many: `x = y = 0`.
                - Swapping needs no temporary variable: `a, b = b, a`.

                Pick names that describe the value: `ticket_price`, `total_runs`, `is_logged_in`. Use `snake_case`, avoid single letters except for short loop counters, and never reuse built-in names like `list`, `str` or `sum` as variables, because that hides the built-in function.
                """,
                """
                ticket_price = 450          # create
                ticket_price = 500          # reassign
                a, b = 10, 20               # multiple assignment
                a, b = b, a                 # swap -> a = 20, b = 10
                """,
            ),
            sec(
                "Built-in data types",
                """
                | Type | Example | Use |
                |---|---|---|
                | `int` | `42`, `-7`, `1_00_000` | whole numbers, any size |
                | `float` | `3.14`, `99.5`, `2e3` | decimals |
                | `complex` | `3 + 4j` | engineering and maths |
                | `str` | `"Ravi"`, `'₹499'` | text |
                | `bool` | `True`, `False` | yes/no answers |
                | `NoneType` | `None` | "no value yet" |

                `type(x)` tells you the type of a value. Integers in Python never overflow: `2 ** 100` works fine. Underscores in numbers are only for readability, so `1_00_000` is one lakh. Floats are stored in binary, which is why `0.1 + 0.2` prints `0.30000000000000004`; use `round()` when displaying money.
                """,
                """
                type(42)        # <class 'int'>
                type(42.0)      # <class 'float'>
                type(2 + 3j)    # <class 'complex'>
                type("42")      # <class 'str'>
                type(None)      # <class 'NoneType'>
                """,
            ),
            sec(
                "Type casting (conversion)",
                """
                Values from `input()` or a file always arrive as **text**. To do maths you must convert them. This is called **type casting**:

                - `int("25")` → `25`, and `int(9.99)` → `9` (it cuts off the decimals, it doesn't round).
                - `float("99.5")` → `99.5`, `float(7)` → `7.0`.
                - `str(450)` → `"450"`, needed when joining numbers to text with `+`.
                - `bool(0)`, `bool("")` and `bool(None)` are `False`; almost everything else is `True`.

                Converting text that isn't a number, such as `int("abc")` or `int("9.5")`, raises a `ValueError`. Python also converts automatically in mixed arithmetic: `3 + 2.5` gives the float `5.5`, because a float can hold both.
                """,
                """
                age = int("19")          # str -> int
                price = float("249.50")  # str -> float
                label = "Total: " + str(500)
                int(9.99)                # 9 (truncates)
                """,
            ),
            sec(
                "Arithmetic and assignment operators",
                """
                | Operator | Meaning | `17 ? 5` |
                |---|---|---|
                | `+` `-` `*` | add, subtract, multiply | 22, 12, 85 |
                | `/` | true division (always a float) | 3.4 |
                | `//` | floor division (whole part) | 3 |
                | `%` | modulus (remainder) | 2 |
                | `**` | power | 1419857 |

                `//` and `%` are a team: `17 // 5` is how many full groups, and `17 % 5` is what's left over. Use them to split 130 minutes into hours and minutes, or to check whether a number is even (`n % 2 == 0`).

                **Assignment operators** are shortcuts: `x += 5` means `x = x + 5`, and the same works for `-=`, `*=`, `/=`, `//=`, `%=` and `**=`.
                """,
                """
                minutes = 130
                hours = minutes // 60     # 2
                left = minutes % 60       # 10
                score = 10
                score += 4                # 14
                """,
            ),
            sec(
                "Comparison, logical, membership and identity",
                """
                - **Comparison** operators `==`, `!=`, `<`, `>`, `<=` and `>=` return `True` or `False`. Python allows chains: `18 <= age < 60`.
                - **Logical** operators combine conditions: `and` (both true), `or` (at least one), `not` (flip). They short-circuit: in `a and b`, `b` isn't checked if `a` is already false.
                - **Membership**: `in` and `not in` test whether a value is inside a string, list or dictionary: `"a" in "chai"`.
                - **Identity**: `is` checks whether two names point to the **same object**, while `==` checks whether the **values** are equal. Use `is` only with `None`: `if result is None:`.

                **Bitwise** operators (`&`, `|`, `^`, `~`, `<<`, `>>`) work on the binary digits of integers: `6 & 3` is `2`, because `110 & 011 = 010`.
                """,
                """
                age = 21
                print(18 <= age < 60 and age != 30)   # True
                print("ai" in "chai")                 # True
                a = [1, 2]; b = [1, 2]
                print(a == b, a is b)                 # True False
                """,
            ),
            sec(
                "Operator precedence",
                """
                When an expression has several operators, Python follows an order of precedence, much like BODMAS in maths. From highest to lowest:

                1. `()` parentheses
                2. `**` power (it groups right to left: `2 ** 3 ** 2` is `2 ** 9`)
                3. unary `-x`, `+x`, `~x`
                4. `*`, `/`, `//`, `%`
                5. `+`, `-`
                6. comparisons `<`, `==`, `in`, `is`, ...
                7. `not`, then `and`, then `or`

                So `2 + 3 * 4` is `14`, not `20`, and `-2 ** 2` is `-4`, because the power happens before the minus. When in doubt, **add parentheses**. They cost nothing and make your intent obvious to the next reader.
                """,
                """
                2 + 3 * 4          # 14
                (2 + 3) * 4        # 20
                -2 ** 2            # -4
                2 ** 3 ** 2        # 512
                """,
            ),
        ],
        [
            "A variable is a name bound to a value with `=`; no type declaration is needed.",
            "Core types: `int`, `float`, `complex`, `str`, `bool` and `None`; check with `type()`.",
            "`input()` gives text: cast it with `int()` or `float()` before doing maths.",
            "`/` always gives a float; `//` gives the floor and `%` the remainder.",
            "`==` compares values; `is` compares identity. Use `is` only for `None`.",
            "`and`/`or` short-circuit, and comparisons can be chained: `0 < x < 10`.",
            "Precedence follows BODMAS-like rules; parentheses make intent clear.",
        ],
        [
            "Using `=` (assignment) where you meant `==` (comparison) in a condition.",
            "Adding text and a number: `\"Total: \" + 500` raises a `TypeError`. Use `str(500)` or an f-string.",
            "Expecting `int(9.99)` to round to 10; it truncates to 9.",
            "Using `is` to compare numbers or strings instead of `==`.",
            "Naming a variable `list`, `sum` or `str`, which hides the built-in function.",
        ],
    ),
    [
        ex(
            "Shopping bill with variables",
            '''
            item = "Cricket bat"
            price = 1299.0          # float: rupees
            quantity = 2            # int
            in_stock = True         # bool
            coupon = None           # no coupon yet

            subtotal = price * quantity
            print("Item:", item)
            print("Subtotal:", subtotal)
            print("Types:", type(price).__name__, type(quantity).__name__, type(in_stock).__name__)
            print("Coupon applied?", coupon is not None)
            ''',
            """
            Each variable holds a different type: text (`str`), a decimal price (`float`), a whole-number quantity (`int`), a yes/no flag (`bool`) and `None` for "nothing yet". Multiplying a float by an int gives a float, `2598.0`. `coupon is not None` is the correct way to check whether something has been set.
            """,
        ),
        ex(
            "Type casting text to numbers",
            '''
            marks_text = "87"          # input() would give text like this
            fees_text = "15499.50"

            marks = int(marks_text)
            fees = float(fees_text)
            print(marks + 10)                  # maths works now
            print(fees * 2)
            print(int(9.99), round(9.99))      # truncate vs round
            print(str(marks) + " out of 100")  # back to text to join
            print(bool(0), bool(""), bool("0"), bool(42))
            ''',
            """
            `"87" + 10` would crash, so we convert first with `int()` and `float()`. `int(9.99)` chops the decimals (9) while `round()` rounds (10). To join a number with text using `+`, convert it with `str()`. The last line shows truthiness: `0` and the empty string are `False`, but the text `"0"` is not empty, so it's `True`.
            """,
        ),
        ex(
            "Floor division and modulus: splitting things up",
            '''
            total_minutes = 135
            hours = total_minutes // 60
            minutes = total_minutes % 60
            print(f"{total_minutes} minutes = {hours} h {minutes} min")

            amount = 2870
            notes_500 = amount // 500
            remaining = amount % 500
            print(f"Rs {amount} = {notes_500} notes of 500 + Rs {remaining}")

            for n in [14, 7]:
                print(n, "is even?", n % 2 == 0)
            print("2 to the power 10 =", 2 ** 10)
            ''',
            """
            `//` answers "how many full groups?" and `%` answers "what's left over?". 135 minutes is 2 full hours with 15 minutes left. The same idea splits ₹2870 into 5 notes of ₹500 and ₹370. `n % 2 == 0` is the standard even-number test, and `**` raises to a power.
            """,
        ),
        ex(
            "Comparison, logic, membership and identity",
            '''
            age = 20
            has_ticket = True
            print("Can enter:", age >= 18 and has_ticket)
            print("Teen:", 13 <= age <= 19)

            snack = "samosa"
            print("'sam' in snack:", "sam" in snack)
            print("pizza not in menu:", "pizza" not in ["idli", "dosa", "vada"])

            list_a = [1, 2, 3]
            list_b = [1, 2, 3]
            list_c = list_a
            print("a == b:", list_a == list_b, "| a is b:", list_a is list_b)
            print("a is c:", list_a is list_c)
            print("6 & 3 =", 6 & 3, "| 2 + 3 * 4 =", 2 + 3 * 4)
            ''',
            """
            `and` needs both conditions to be true. The chain `13 <= age <= 19` is a neat Python feature. `in` checks membership in strings and lists. `list_a` and `list_b` have **equal values** (`==` is True) but are **different objects** (`is` is False), while `list_c` is just another name for `list_a`. Finally, `6 & 3` works bit by bit, and `*` is done before `+`.
            """,
        ),
    ],
    [
        mcq(
            "What is the result of `7 / 2` in Python 3?",
            ["3.5", "3", "4", "3.0"],
            "3.5",
            "The `/` operator always performs true division and returns a float. Use `//` if you want the whole-number part, 3.",
        ),
        mcq(
            "Which operator checks whether two variables refer to the very same object in memory?",
            ["is", "==", "in", "="],
            "is",
            "`is` compares identity (the same object), `==` compares values, `in` tests membership and `=` assigns.",
        ),
        mcq(
            "What does `int(\"12.5\")` do?",
            ["Raises a ValueError", "Returns 12", "Returns 13", "Returns 12.5"],
            "Raises a ValueError",
            "`int()` can't read a decimal string directly. Use `int(float(\"12.5\"))` to get 12.",
        ),
        mcq(
            "What is the value of `2 + 3 * 2 ** 2`?",
            ["14", "100", "20", "50"],
            "14",
            "Power first (`2 ** 2 = 4`), then multiplication (`3 * 4 = 12`), then addition (`2 + 12 = 14`).",
        ),
        out(
            "What is printed?",
            '''
            a, b = 17, 5
            print(a // b, a % b)
            ''',
            "17 contains 5 three full times (`17 // 5 = 3`) with 2 left over (`17 % 5 = 2`).",
        ),
        out(
            "What is the output?",
            '''
            x = 10
            x += 5
            x *= 2
            print(x)
            ''',
            "`x += 5` makes it 15, then `x *= 2` doubles it to 30. Assignment operators update the variable in place.",
        ),
        out(
            "What does this print?",
            '''
            print(bool(""), bool(" "), bool(0.0), bool([0]))
            ''',
            "Empty things and zero are falsy. A string with a space isn't empty, and a list containing `0` still has one item, so both are truthy.",
        ),
        fill(
            "Fill in the operator that gives the remainder, so the code checks for an odd number.",
            '''
            n = 9
            print(n ____ 2 == 1)
            ''',
            "%",
            "`%` returns the remainder of division. An odd number leaves remainder 1 when divided by 2.",
        ),
        fill(
            "Fill in the function that converts the text to a decimal number.",
            '''
            price_text = "349.99"
            price = ____(price_text)
            print(price + 0.01)
            ''',
            "float",
            "`float()` converts a numeric string with a decimal point into a float, so arithmetic works.",
        ),
        fill(
            "Fill in the keyword so the line prints `True` when `result` has not been set.",
            '''
            result = None
            print(result ____ None)
            ''',
            "is",
            "`None` is a single object, so the idiomatic check is `result is None` rather than `result == None`.",
        ),
    ],
    [
        iv(
            "basic",
            "What are the basic data types in Python?",
            """
            - **Numeric**: `int` (unlimited size), `float` (64-bit decimal), `complex` (`3+4j`).
            - **Text**: `str`.
            - **Boolean**: `bool` (`True`/`False`, a subclass of `int`).
            - **None**: `NoneType`, the single value `None`.
            - **Collections**: `list`, `tuple`, `range`, `dict`, `set` and `frozenset`.

            Use `type()` or `isinstance()` to check a value's type.

            💡 Interview tip: add that `bool` is a subclass of `int`, so `True + True == 2`; it surprises many interviewers.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `/` and `//`?",
            """
            `/` is **true division** and always returns a float: `7 / 2 == 3.5` and `6 / 2 == 3.0`. `//` is **floor division**: it divides and rounds **down** to the nearest whole number. With ints it returns an int: `7 // 2 == 3`. Because it floors rather than truncates, `-7 // 2` is `-4`, not `-3`.

            💡 Interview tip: the negative-number case (`-7 // 2 == -4`) is a favourite follow-up, so mention it before they ask.
            """,
        ),
        iv(
            "basic",
            "What is type casting? Give examples.",
            """
            Type casting converts a value from one type to another with constructor functions:

            ```python
            int("42")     # 42
            float("3.5")  # 3.5
            str(99)       # "99"
            int(7.9)      # 7  (truncates)
            list("abc")   # ['a', 'b', 'c']
            ```

            **Implicit** conversion happens automatically in safe cases (`3 + 2.0` → `5.0`). **Explicit** conversion is when you call the function yourself. Invalid conversions raise `ValueError`.

            💡 Interview tip: mention that `input()` always returns a string, which is why casting matters in real programs.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `=` and `==`?",
            """
            `=` is the **assignment operator**: it binds a name to a value (`x = 5`). `==` is the **equality operator**: it compares two values and returns `True` or `False` (`x == 5`). Using `=` inside an `if` condition is a `SyntaxError` in Python, which prevents a classic C bug. The walrus operator `:=` (Python 3.8+) is the only way to assign inside an expression.

            💡 Interview tip: mentioning that Python blocks `if x = 5:` at compile time shows you know a real language design decision.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `is` and `==`?",
            """
            `==` checks **value equality** (it calls `__eq__`). `is` checks **identity**: are both names bound to the same object (`id(a) == id(b)`)?

            ```python
            a = [1, 2]; b = [1, 2]
            a == b   # True
            a is b   # False
            ```

            Small integers (-5 to 256) and some strings are cached by CPython, so `is` may *seem* to work for them; that is an implementation detail. Use `is` only for singletons such as `None`, `True` and `False`.

            💡 Interview tip: bring up the small-integer cache yourself; it's the trap behind most `is` questions.
            """,
        ),
        iv(
            "intermediate",
            "Explain truthy and falsy values in Python.",
            """
            Every object has a boolean value, used by `if`, `while`, `and`, `or` and `bool()`.

            **Falsy**: `False`, `None`, `0`, `0.0`, `0j`, `""`, `[]`, `()`, `{}`, `set()` and `range(0)`.
            **Truthy**: everything else, including `"0"`, `" "` and `[0]`.

            That's why `if items:` is the Pythonic way to test "is the list non-empty". Your own classes can control this with `__bool__` or `__len__`.

            💡 Interview tip: give the `"0"` example; candidates who know it is truthy clearly understand the rule.
            """,
        ),
        iv(
            "intermediate",
            "How do `and` and `or` short-circuit, and what do they return?",
            """
            `a and b` returns `a` if `a` is falsy, without evaluating `b`; otherwise it returns `b`. `a or b` returns `a` if `a` is truthy; otherwise it returns `b`. They return one of the **operands**, not necessarily `True` or `False`:

            ```python
            name = "" or "Guest"    # "Guest"
            0 and 1/0               # 0, no ZeroDivisionError
            ```

            This is used for default values and to guard risky checks like `if user and user.is_admin:`.

            💡 Interview tip: the `"" or "Guest"` default-value trick is a practical example interviewers love.
            """,
        ),
        iv(
            "intermediate",
            "Why does `0.1 + 0.2 == 0.3` return False?",
            """
            Floats are stored in **binary (IEEE 754)**, and decimals like 0.1 have no exact binary form, just as 1/3 has no exact decimal form. The tiny errors add up: `0.1 + 0.2` is `0.30000000000000004`.

            Fixes:
            - compare with a tolerance: `math.isclose(0.1 + 0.2, 0.3)`
            - round for display: `round(x, 2)`
            - for money, use `decimal.Decimal("0.10")` or store paise as integers.

            💡 Interview tip: saying "store money as integer paise or use Decimal" shows you think about real billing systems.
            """,
        ),
        iv(
            "advanced",
            "Are Python variables boxes that hold values?",
            """
            No. A Python variable is a **name bound to an object**, more like a label than a box. `a = [1, 2]; b = a` creates one list with two names, so `b.append(3)` also changes what `a` shows. Assignment never copies; it only binds a name.

            Every object has an identity (`id()`), a type and a value. **Immutable** objects (`int`, `str`, `tuple`) can't change, so "changing" them rebinds the name to a new object. **Mutable** objects (`list`, `dict`) change in place.

            💡 Interview tip: the `b = a` list example explains aliasing, mutability and copying in one go; draw it.
            """,
        ),
        iv(
            "advanced",
            "What is the walrus operator `:=` and when would you use it?",
            """
            The **assignment expression** `:=` (Python 3.8+) assigns a value *and* returns it, so you can assign inside an expression:

            ```python
            data = [3, 8, 1, 9]
            if (n := len(data)) > 3:
                print(f"{n} items is too many")
            ```

            It avoids computing something twice, for example in `while (line := f.readline()):` loops or comprehensions that filter on a computed value. Overusing it hurts readability, so keep it for cases where it removes repetition.

            💡 Interview tip: give the `while (line := ...)` example; it's the use case the feature was designed for.
            """,
        ),
    ],
    [
        prob(
            "vars-split-minutes",
            "Hours and minutes",
            "easy",
            """
            Write a function `split_minutes(total)` that converts a number of minutes into a tuple `(hours, minutes)`.

            **Example:** `split_minutes(135)` returns `(2, 15)`.
            """,
            "split_minutes",
            '''
            def split_minutes(total):
                """Return (hours, minutes) for a number of minutes."""
                return (0, 0)
            ''',
            [
                ("(135,)", "(2, 15)"),
                ("(59,)", "(0, 59)"),
                ("(0,)", "(0, 0)"),
                ("(60,)", "(1, 0)"),
                ("(1441,)", "(24, 1)"),
            ],
            [
                "Floor division `//` by 60 gives the full hours.",
                "The modulus `%` by 60 gives the minutes left over.",
            ],
            '''
            def split_minutes(total):
                """Return (hours, minutes) for a number of minutes."""
                hours = total // 60      # full hours
                minutes = total % 60     # what's left over
                return (hours, minutes)
            ''',
        ),
        prob(
            "vars-bill-with-gst",
            "Bill with GST",
            "medium",
            """
            Write a function `bill_total(price, quantity, gst_percent)` that returns the final bill **rounded to 2 decimal places**:

            `total = price × quantity`, plus `gst_percent`% of that.

            **Example:** `bill_total(100, 3, 18)` returns `354.0` (300 + 18% GST = 354).
            """,
            "bill_total",
            '''
            def bill_total(price, quantity, gst_percent):
                """Return price * quantity plus GST, rounded to 2 decimals."""
                return price * quantity
            ''',
            [
                ("(100, 3, 18)", "354.0"),
                ("(499.99, 2, 5)", "1049.98"),
                ("(250, 0, 18)", "0.0"),
                ("(999, 1, 0)", "999.0"),
                ("(12.5, 4, 12)", "56.0"),
            ],
            [
                "First compute `subtotal = price * quantity`, then add `subtotal * gst_percent / 100`.",
                "Use `round(value, 2)` on the final answer, not on the parts.",
            ],
            '''
            def bill_total(price, quantity, gst_percent):
                """Return price * quantity plus GST, rounded to 2 decimals."""
                subtotal = price * quantity
                gst = subtotal * gst_percent / 100   # percent -> fraction
                return round(subtotal + gst, 2)
            ''',
        ),
        prob(
            "vars-digit-sum",
            "Sum of digits",
            "hard",
            """
            Write a function `digit_sum(n)` that returns the sum of the digits of the integer `n`, **using only arithmetic operators** (`//` and `%`), not strings. Negative numbers use their absolute value.

            **Examples:** `digit_sum(4729)` returns `22` (4 + 7 + 2 + 9); `digit_sum(-305)` returns `8`.
            """,
            "digit_sum",
            '''
            def digit_sum(n):
                """Return the sum of the digits of n (sign ignored)."""
                total = 0
                return total
            ''',
            [
                ("(4729,)", "22"),
                ("(-305,)", "8"),
                ("(0,)", "0"),
                ("(7,)", "7"),
                ("(10000000001,)", "2"),
            ],
            [
                "`n % 10` gives the last digit and `n // 10` removes it.",
                "Start with `n = abs(n)` and repeat in a `while n > 0:` loop.",
            ],
            '''
            def digit_sum(n):
                """Return the sum of the digits of n (sign ignored)."""
                n = abs(n)          # ignore the minus sign
                total = 0
                while n > 0:
                    total += n % 10   # take the last digit
                    n //= 10          # drop the last digit
                return total
            ''',
        ),
    ],
    [
        "Got a TypeError when adding text and a number? Ask me which conversion fits.",
        "Confused by `//` and `%`? Give me two numbers and I'll help you reason through both, step by step.",
        "Ask me why `0.1 + 0.2` isn't exactly 0.3; I'll explain without heavy maths.",
        "Not sure whether to use `is` or `==`? Show me the line and I'll give you a hint.",
    ],
)
