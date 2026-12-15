"""Unit I, topic 3: Conditional statements."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        Programs need to make **decisions**: pass or fail, discount or no discount, train ticket for an adult or a child. **Conditional statements** (`if`, `elif`, `else`) run a block of code only when a condition is `True`. Once you master them, your programs stop doing the same thing every time and start reacting to data.
        """,
        [
            sec(
                "The if statement",
                """
                An `if` statement checks a **condition**, an expression that is `True` or `False`. If it's true, the indented block below runs; if not, Python skips it and carries on.

                - The line ends with a **colon** `:`.
                - The block is **indented** (4 spaces). Every line at that indentation belongs to the `if`.
                - Conditions usually use comparison operators (`==`, `!=`, `<`, `>=`, ...) and can be combined with `and`, `or` and `not`.

                A plain `if` is perfect for optional extra actions, such as "if the order is above ₹500, add free delivery". When the condition is false, nothing special happens and the program simply continues.
                """,
                """
                if condition:
                    statement_1     # runs only when condition is True
                    statement_2
                next_statement      # always runs
                """,
                """
                flowchart TD
                    A[Start] --> B{condition True?}
                    B -- Yes --> C[Run the if-block]
                    C --> D[Next statement]
                    B -- No --> D
                """,
            ),
            sec(
                "if-else: choosing between two paths",
                """
                Add `else` when there are exactly **two outcomes** and one of them must happen: pass or fail, even or odd, eligible or not. Python runs the `if` block when the condition is true and the `else` block otherwise, never both and never neither.

                `else` has no condition of its own. It lines up with its `if` and ends with a colon. Keep the two branches short and focused; if both branches do almost the same work, move the shared lines outside the `if-else` so you don't repeat yourself.

                Think of `if-else` as a fork in the road: whichever way you go, you meet again at the first unindented line after the `else` block.
                """,
                """
                if marks >= 35:
                    print("Pass")
                else:
                    print("Fail")
                print("Result declared")   # runs after either branch
                """,
                """
                flowchart TD
                    A[Start] --> B{marks >= 35?}
                    B -- Yes --> C[print Pass]
                    B -- No --> D[print Fail]
                    C --> E[Result declared]
                    D --> E
                """,
            ),
            sec(
                "if-elif-else: many choices",
                """
                When there are **more than two** outcomes, chain conditions with `elif` (short for "else if"). Python checks them **top to bottom** and runs the **first** block whose condition is true, then skips the rest. The final `else` catches everything that didn't match.

                Order matters. For grades, check the highest band first: `marks >= 90`, then `>= 75`, and so on. If you check `>= 35` first, a 95 would get the lowest passing grade, because that condition is already true.

                You can have as many `elif` branches as you need, and the `else` is optional. Without it, nothing happens when no condition matches.
                """,
                """
                if marks >= 90:
                    grade = "O"
                elif marks >= 75:
                    grade = "A"
                elif marks >= 35:
                    grade = "P"
                else:
                    grade = "F"
                """,
            ),
            sec(
                "Nested if-else",
                """
                A conditional can sit **inside** another one. This is called **nesting**. The inner `if` is checked only when the outer condition is true. It models step-by-step decisions: "If the person is 18 or older, then check whether they have a voter ID."

                Each level adds 4 more spaces of indentation, so deep nesting quickly becomes hard to read. Two practical tips:

                - Combine conditions with `and` when the inner block has no `else`: `if age >= 18 and has_id:`.
                - Handle the simple "reject" cases first and use `elif`/`else` for the rest, instead of nesting three or four levels deep.

                Nesting is correct and sometimes the clearest choice, but flatter code is usually easier to test.
                """,
                """
                if age >= 18:
                    if has_voter_id:
                        print("You can vote")
                    else:
                        print("Get your voter ID first")
                else:
                    print("Too young to vote")
                """,
            ),
            sec(
                "Ternary expression and truthy values",
                """
                For a simple either-or **value**, Python has a one-line **conditional expression** (often called the ternary operator):

                `result = value_if_true if condition else value_if_false`

                For example, `status = "Pass" if marks >= 35 else "Fail"`. Use it only for short choices; a full `if-else` is clearer for anything longer.

                Conditions don't have to be comparisons. Python treats empty or zero values as **falsy**: `0`, `0.0`, `""`, `[]`, `{}` and `None`. Everything else is **truthy**. So `if name:` means "if name is not empty", and `if not cart:` means "if the cart is empty". This makes checks short and readable.
                """,
                """
                status = "Pass" if marks >= 35 else "Fail"

                name = ""
                if not name:
                    name = "Guest"     # empty string is falsy
                """,
            ),
        ],
        [
            "`if` runs its indented block only when the condition is `True`.",
            "`if-else` picks exactly one of two blocks.",
            "`elif` chains are checked top to bottom, and only the first true branch runs.",
            "Order `elif` conditions from most specific (highest) to least specific.",
            "Nested `if` statements check a second condition only when the first is true.",
            "The conditional expression `a if cond else b` chooses between two values on one line.",
            "Empty strings, empty lists, `0` and `None` are falsy; most other values are truthy.",
        ],
        [
            "Using `=` instead of `==` in a condition: `if marks = 35:` is a `SyntaxError`.",
            "Forgetting the colon at the end of `if`, `elif` or `else` lines.",
            "Ordering grade checks from lowest to highest, so every passing student gets the lowest grade.",
            "Writing `if x == 1 or 2:`, which is always true. Write `if x == 1 or x == 2:` or `if x in (1, 2):`.",
            "Indenting `else` differently from its `if`, which breaks the pairing.",
        ],
    ),
    [
        ex(
            "Free delivery check",
            '''
            order_total = 640
            delivery = 40

            if order_total >= 500:
                delivery = 0
                print("Yay! Free delivery unlocked.")

            print("Order total:", order_total)
            print("Delivery charge:", delivery)
            print("Amount to pay:", order_total + delivery)
            ''',
            """
            The condition `order_total >= 500` is `True` for ₹640, so the indented block runs: delivery becomes 0 and a message is printed. The last three lines are not indented, so they run whatever the order total is. Change `order_total` to 300 and run again to see the block being skipped.
            """,
        ),
        ex(
            "Marks to grade with elif",
            '''
            def grade(marks):
                if marks >= 90:
                    return "O (Outstanding)"
                elif marks >= 75:
                    return "A (Very good)"
                elif marks >= 60:
                    return "B (Good)"
                elif marks >= 35:
                    return "P (Pass)"
                else:
                    return "F (Fail)"

            for m in [96, 81, 64, 35, 22]:
                print(m, "->", grade(m))
            ''',
            """
            Python checks each condition from the top and returns at the **first** true one. 81 fails `>= 90` but passes `>= 75`, so it gets A. Because the highest band is checked first, a 96 never falls into a lower band. The `else` catches everything below 35.
            """,
        ),
        ex(
            "Train ticket price with nested if",
            '''
            def ticket_price(age, is_student):
                base = 500
                if age < 5:
                    return 0                      # infants travel free
                else:
                    if age >= 60:
                        return base * 60 // 100   # 40% senior discount
                    elif is_student:
                        return base * 75 // 100   # 25% student discount
                    else:
                        return base

            print("Age 3:", ticket_price(3, False))
            print("Age 65:", ticket_price(65, False))
            print("Age 19 student:", ticket_price(19, True))
            print("Age 30:", ticket_price(30, False))
            ''',
            """
            The outer `if` handles infants. Only for everyone else does the inner `if-elif-else` decide between senior, student and full fare. `base * 60 // 100` keeps the price a whole number of rupees. Each call follows exactly one path through the decision tree.
            """,
        ),
        ex(
            "Ternary expression and truthy values",
            '''
            marks = 48
            result = "Pass" if marks >= 35 else "Fail"
            print("Result:", result)

            for n in [7, 12]:
                kind = "even" if n % 2 == 0 else "odd"
                print(n, "is", kind)

            username = ""
            cart = ["notebook", "pen"]
            print("Hello,", username if username else "Guest")
            if cart:
                print("Items in cart:", len(cart))
            ''',
            """
            The conditional expression picks one of two values in a single line. An empty string is **falsy**, so `username if username else "Guest"` prints Guest. A non-empty list is **truthy**, so `if cart:` runs. This is the Pythonic way to ask "is it empty?".
            """,
        ),
    ],
    [
        mcq(
            "What does this print? `x = 15` then `if x > 10: print('A')` `elif x > 5: print('B')` `else: print('C')`",
            ["A", "B", "A and B", "C"],
            "A",
            "Only the **first** true branch runs. `x > 10` is already true, so the `elif` is never checked even though it's also true.",
        ),
        mcq(
            "Which line correctly checks whether `day` is `\"Sat\"` or `\"Sun\"`?",
            ['if day == "Sat" or day == "Sun":', 'if day == "Sat" or "Sun":', 'if day = "Sat" or "Sun":', 'if day is "Sat" or "Sun":'],
            'if day == "Sat" or day == "Sun":',
            "In `day == \"Sat\" or \"Sun\"`, the right side is just `\"Sun\"`, a non-empty string that is always truthy. Each comparison must be written in full (or use `day in (\"Sat\", \"Sun\")`).",
        ),
        mcq(
            "Which value is falsy in Python?",
            ["[]", '"False"', "-1", "[0]"],
            "[]",
            "An empty list is falsy. The string `\"False\"` is non-empty, `-1` is non-zero and `[0]` has one item, so all three are truthy.",
        ),
        mcq(
            "In a grading program, why should `if marks >= 90` come before `elif marks >= 35`?",
            [
                "Otherwise high marks would match the lower band first",
                "Python requires larger numbers first",
                "elif only works with smaller numbers",
                "It makes the program run faster",
            ],
            "Otherwise high marks would match the lower band first",
            "Branches are checked top to bottom and only the first true one runs. A 95 is also `>= 35`, so the lower check would catch it first.",
        ),
        out(
            "What is printed?",
            '''
            temp = 31
            if temp > 35:
                print("Hot")
            elif temp > 25:
                print("Warm")
            else:
                print("Cool")
            ''',
            "31 is not above 35, so the first branch is skipped. It is above 25, so `Warm` prints and the `else` is skipped.",
        ),
        out(
            "What is the output?",
            '''
            age = 16
            has_permission = True
            if age >= 18:
                print("Allowed")
            else:
                if has_permission:
                    print("Allowed with parent")
                else:
                    print("Not allowed")
            ''',
            "The outer condition is false, so Python enters the outer `else`. Inside, `has_permission` is true, so the nested `if` prints `Allowed with parent`.",
        ),
        out(
            "What does this print?",
            '''
            items = []
            message = "Cart has items" if items else "Cart is empty"
            print(message)
            ''',
            "An empty list is falsy, so the conditional expression picks the value after `else`.",
        ),
        fill(
            "Fill in the keyword for the middle branch.",
            '''
            n = 0
            if n > 0:
                print("positive")
            ____ n < 0:
                print("negative")
            else:
                print("zero")
            ''',
            "elif",
            "`elif` adds another condition to the chain. Python checks it only if the `if` above was false.",
        ),
        fill(
            "Fill in the comparison operator so the code prints `Equal`.",
            '''
            a = 7
            b = 7
            if a ____ b:
                print("Equal")
            ''',
            "==",
            "`==` compares two values. A single `=` assigns and isn't allowed in a condition.",
        ),
        fill(
            "Fill in the keyword that completes this one-line conditional expression.",
            '''
            marks = 82
            label = "Distinction" if marks >= 75 ____ "Pass"
            print(label)
            ''',
            "else",
            "The pattern is `value_if_true if condition else value_if_false`; the `else` part is required.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between `if-elif-else` and multiple separate `if` statements?",
            """
            In an `if-elif-else` chain, Python stops at the **first** true condition, so exactly one block runs. With several separate `if` statements, **every** condition is checked and **several** blocks can run.

            ```python
            x = 95
            if x > 90: print("A")
            if x > 50: print("pass")   # also runs
            ```

            Use a chain for mutually exclusive outcomes (grades) and separate `if`s for independent checks (send an email *and* update a log).

            💡 Interview tip: mention that the chain is also slightly faster, because it stops checking early.
            """,
        ),
        iv(
            "basic",
            "Does Python have a switch statement?",
            """
            Before Python 3.10 there was no `switch`. People used `if-elif-else` chains or a dictionary that maps keys to values or functions. Python 3.10 added **structural pattern matching** with `match`/`case`:

            ```python
            match day:
                case "Sat" | "Sun":
                    print("Weekend")
                case _:
                    print("Weekday")
            ```

            `match` is more powerful than a classic switch: it can also unpack tuples, lists and objects.

            💡 Interview tip: mention both the dictionary-dispatch pattern and `match`; it shows you know the old and the new ways.
            """,
        ),
        iv(
            "basic",
            "What is the ternary (conditional) expression in Python?",
            """
            It's a one-line `if-else` that produces a **value**:

            ```python
            status = "Adult" if age >= 18 else "Minor"
            ```

            The order is `value_if_true if condition else value_if_false`, which is different from C's `cond ? a : b`. Only one of the two values is evaluated. Use it for short, simple choices; nesting several ternaries makes code hard to read.

            💡 Interview tip: point out the unusual order (value first, then the condition); it's a common slip in live coding.
            """,
        ),
        iv(
            "basic",
            "What happens if no condition matches and there is no else?",
            """
            Nothing. Python skips every block in the chain and continues with the next statement after it. `else` is **optional**. The danger is that a variable assigned only inside the branches may never be created:

            ```python
            if marks >= 35:
                result = "Pass"
            print(result)   # NameError when marks < 35
            ```

            Fix it with an `else` branch, or by giving the variable a default value before the `if`.

            💡 Interview tip: spotting this `NameError` risk in code review is a sign of an experienced developer.
            """,
        ),
        iv(
            "intermediate",
            "Why is `if x == 1 or 2:` a bug?",
            """
            It's read as `(x == 1) or 2`. When `x == 1` is false, the expression becomes `2`, which is a non-zero number and therefore **truthy**, so the condition is **always true**. Write each comparison in full, or use membership:

            ```python
            if x == 1 or x == 2: ...
            if x in (1, 2): ...      # cleaner
            ```

            💡 Interview tip: explain *why* it's always true (truthiness of `2`), not just that it's wrong.
            """,
        ),
        iv(
            "intermediate",
            "How do you avoid deeply nested if statements?",
            """
            - **Guard clauses / early return**: handle the invalid cases first and `return` (or `continue` in a loop) so the main logic isn't indented.
            - **Combine conditions** with `and`/`or` when there's no separate `else` branch.
            - Use **elif** instead of an `if` inside an `else`.
            - Use a **dictionary lookup** for value-to-result mappings.

            ```python
            def fee(age):
                if age < 5:
                    return 0
                if age >= 60:
                    return 300
                return 500
            ```

            💡 Interview tip: name the "guard clause" pattern explicitly; it's the term reviewers use.
            """,
        ),
        iv(
            "intermediate",
            "What are chained comparisons?",
            """
            Python lets you chain comparison operators the way you write them in maths:

            ```python
            if 18 <= age < 60:
                print("Working age")
            ```

            `a < b < c` means `a < b and b < c`, but `b` is evaluated only **once**. Any comparison operators can be chained, for example `a == b == c`. It's clearer and avoids repeating the variable.

            💡 Interview tip: mention that `b` is evaluated only once, which matters if `b` is a function call.
            """,
        ),
        iv(
            "intermediate",
            "Can you put an assignment inside an if condition?",
            """
            Not with `=`; that's a `SyntaxError`, which prevents the classic `if (x = 5)` bug from C. Since Python 3.8 you can use the **walrus operator** `:=`, which assigns and returns the value:

            ```python
            if (n := len(marks)) > 5:
                print(f"{n} subjects")
            ```

            It's useful when you need a computed value both in the condition and inside the block, without calculating it twice.

            💡 Interview tip: add a sentence on readability; use `:=` only when it clearly removes repetition.
            """,
        ),
        iv(
            "advanced",
            "How does `match`/`case` differ from an if-elif chain?",
            """
            `match` performs **structural pattern matching**: besides comparing values, it can destructure data and bind names:

            ```python
            match point:
                case (0, 0):
                    print("Origin")
                case (x, 0):
                    print(f"On the x-axis at {x}")
                case _:
                    print("Somewhere else")
            ```

            Patterns can match literals, sequences, mappings and class attributes, and take guards (`case x if x > 0:`). An `if` chain is better for range checks like grades; `match` shines when the *shape* of the data decides what to do.

            💡 Interview tip: say a bare name in a `case` *captures* a value instead of comparing; it's the classic gotcha.
            """,
        ),
        iv(
            "advanced",
            "How can you replace a long if-elif chain with a dictionary?",
            """
            When each branch maps a key to a value or an action, a **dictionary** is shorter and faster (an O(1) lookup instead of checking each condition):

            ```python
            def add(a, b): return a + b
            def sub(a, b): return a - b

            ops = {"+": add, "-": sub}
            result = ops.get(symbol, lambda a, b: None)(5, 3)
            ```

            `.get()` with a default plays the role of the final `else`. It also makes adding a new case a one-line change. It doesn't fit range checks such as "marks between 75 and 89".

            💡 Interview tip: call it "dispatch table" or "dictionary dispatch"; interviewers recognise the term.
            """,
        ),
    ],
    [
        prob(
            "cond-even-odd",
            "Even or odd",
            "easy",
            """
            Write a function `even_or_odd(n)` that returns `"Even"` if `n` is even and `"Odd"` otherwise.

            **Example:** `even_or_odd(14)` returns `"Even"`; `even_or_odd(7)` returns `"Odd"`.
            """,
            "even_or_odd",
            '''
            def even_or_odd(n):
                """Return "Even" or "Odd"."""
                return "Odd"
            ''',
            [
                ("(14,)", "'Even'"),
                ("(7,)", "'Odd'"),
                ("(0,)", "'Even'"),
                ("(-3,)", "'Odd'"),
                ("(1000000,)", "'Even'"),
            ],
            [
                "A number is even when `n % 2 == 0`.",
                "`-3 % 2` is `1` in Python, so the same test works for negative numbers.",
            ],
            '''
            def even_or_odd(n):
                """Return "Even" or "Odd"."""
                if n % 2 == 0:      # no remainder when divided by 2
                    return "Even"
                else:
                    return "Odd"
            ''',
        ),
        prob(
            "cond-marks-grade",
            "Marks to grade",
            "medium",
            """
            Write `grade(marks)` that returns a grade for marks out of 100:

            | Marks | Grade |
            |---|---|
            | 90-100 | `"O"` |
            | 75-89 | `"A"` |
            | 60-74 | `"B"` |
            | 35-59 | `"P"` |
            | 0-34 | `"F"` |

            If marks are below 0 or above 100, return `"Invalid"`.

            **Example:** `grade(82)` returns `"A"`.
            """,
            "grade",
            '''
            def grade(marks):
                """Return the grade letter for marks out of 100."""
                return "F"
            ''',
            [
                ("(82,)", "'A'"),
                ("(35,)", "'P'"),
                ("(100,)", "'O'"),
                ("(-5,)", "'Invalid'"),
                ("(34,)", "'F'"),
            ],
            [
                "Check the invalid range first, then the grades from highest to lowest.",
                "With an `elif` chain each condition only needs a lower bound, like `elif marks >= 75:`.",
            ],
            '''
            def grade(marks):
                """Return the grade letter for marks out of 100."""
                if marks < 0 or marks > 100:   # guard clause for bad input
                    return "Invalid"
                elif marks >= 90:
                    return "O"
                elif marks >= 75:
                    return "A"
                elif marks >= 60:
                    return "B"
                elif marks >= 35:
                    return "P"
                else:
                    return "F"
            ''',
        ),
        prob(
            "cond-leap-year",
            "Leap year",
            "hard",
            """
            Write `is_leap(year)` that returns `True` if `year` is a leap year in the Gregorian calendar:

            - divisible by 4 **and** not divisible by 100, **or**
            - divisible by 400.

            **Examples:** `is_leap(2024)` is `True`, `is_leap(1900)` is `False`, `is_leap(2000)` is `True`.
            """,
            "is_leap",
            '''
            def is_leap(year):
                """Return True if year is a Gregorian leap year."""
                return year % 4 == 0
            ''',
            [
                ("(2024,)", "True"),
                ("(2023,)", "False"),
                ("(1900,)", "False"),
                ("(2000,)", "True"),
                ("(2100,)", "False"),
            ],
            [
                "Century years (divisible by 100) are leap years only if they're also divisible by 400.",
                "One expression can do it: `(year % 4 == 0 and year % 100 != 0) or year % 400 == 0`.",
            ],
            '''
            def is_leap(year):
                """Return True if year is a Gregorian leap year."""
                if year % 400 == 0:        # 2000, 2400
                    return True
                if year % 100 == 0:        # 1900, 2100 are not leap years
                    return False
                return year % 4 == 0       # every 4th year otherwise
            ''',
        ),
    ],
    [
        "If more than one branch seems to match, ask me which one Python picks and why.",
        "Paste your grade ladder and I'll hint at whether the order of conditions is right.",
        "Ask me to turn a nested if into a flatter version, one step at a time.",
        "Confused about truthy and falsy? Give me a value and I'll help you predict how `if` treats it.",
    ],
)
