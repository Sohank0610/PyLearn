"""Unit III, topic 20: Exception handling."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    3,
    theory(
        """
        Real programs meet bad input, missing files and network failures. An **exception** is Python's way of signalling that something went wrong while the program was running. **Exception handling** with `try`, `except`, `else` and `finally` lets your program react calmly, showing a friendly message or using a default value, instead of crashing with a traceback.
        """,
        [
            sec(
                "Errors vs exceptions",
                """
                - **Syntax errors** happen before the program runs, when Python can't even read your code: a missing colon, unbalanced brackets, wrong indentation. You must fix the code; they can't be "handled".
                - **Exceptions** happen **while** the program runs, even when the code is valid: dividing by zero, converting `"abc"` to an int, opening a file that doesn't exist, or reading a missing dictionary key.

                Common built-in exceptions: `ZeroDivisionError`, `ValueError` (right type, wrong value), `TypeError` (wrong type), `KeyError`, `IndexError`, `FileNotFoundError`, `NameError` and `AttributeError`.

                An unhandled exception stops the program and prints a **traceback** showing the line where it happened and the exception's type and message. Read tracebacks from the **bottom up**.
                """,
                """
                int("abc")        # ValueError: invalid literal for int() with base 10: 'abc'
                10 / 0            # ZeroDivisionError: division by zero
                [1, 2][5]         # IndexError: list index out of range
                {"a": 1}["b"]     # KeyError: 'b'
                """,
            ),
            sec(
                "try and except",
                """
                Put the risky code in a `try` block and the recovery code in an `except` block:

                ```python
                try:
                    age = int(text)
                except ValueError:
                    age = 0
                ```

                If the `try` block raises a matching exception, Python **jumps** straight to the `except` block; the rest of the `try` block is skipped. If nothing goes wrong, the `except` block is skipped.

                - Catch **specific** exceptions, and you can have several `except` blocks, checked top to bottom: `except ValueError:` then `except ZeroDivisionError:`.
                - Group exceptions that need the same handling: `except (ValueError, TypeError):`.
                - `except ValueError as err:` gives you the exception object, so you can show `err`.

                Keep the `try` block small, containing only the lines that can actually fail.
                """,
                """
                try:
                    result = int(a) / int(b)
                except ValueError:
                    print("Please enter numbers only")
                except ZeroDivisionError as err:
                    print("Cannot divide:", err)
                """,
                """
                flowchart TD
                    A[try block] --> B{Exception raised?}
                    B -- No --> C[else block]
                    B -- Yes --> D{Matching except?}
                    D -- Yes --> E[except block]
                    D -- No --> F[Exception travels up]
                    C --> G[finally block]
                    E --> G
                    F --> G
                """,
            ),
            sec(
                "else and finally",
                """
                Two optional blocks complete the picture:

                - **`else`** runs only if the `try` block finished **without** an exception. Put the "success" code here, so it isn't accidentally covered by the `except`.
                - **`finally`** runs **always**: after success, after a handled exception, and even when an exception isn't caught or the function `return`s inside `try`. Use it for cleanup, such as closing a file or releasing a connection.

                The full order is `try` → `except` (if needed) → `else` (if no exception) → `finally` (always).

                For files and similar resources, the `with` statement is usually simpler than `finally`: `with open("marks.txt") as f:` closes the file automatically, even if an error occurs inside the block.
                """,
                """
                try:
                    n = int("42")
                except ValueError:
                    print("bad number")
                else:
                    print("converted:", n)     # only when no exception
                finally:
                    print("done")              # always
                """,
            ),
            sec(
                "except with no exception named",
                """
                A bare `except:` (with no exception type) catches **everything**, including exceptions you never expected and even `KeyboardInterrupt` (Ctrl+C) and `SystemExit`. That's why it's **discouraged**:

                - it hides real bugs: a typo that causes a `NameError` is silently swallowed,
                - it makes programs hard to stop and hard to debug,
                - you can't tell what actually went wrong.

                If you truly need a catch-all (for example to log an error at the top level of a web server), write `except Exception as err:` and **log or show** `err`. `Exception` excludes `KeyboardInterrupt` and `SystemExit`, and naming the error keeps the information. Better still, catch the specific exceptions you expect and let unexpected ones surface.
                """,
                """
                try:
                    risky()
                except:                      # discouraged: catches everything
                    pass

                try:
                    risky()
                except Exception as err:     # better catch-all: still reports
                    print("Unexpected error:", err)
                """,
            ),
            sec(
                "raise and custom exceptions",
                """
                Use **`raise`** to signal an error yourself when input breaks your rules:

                `raise ValueError("Marks must be between 0 and 100")`

                Raising early, with a clear message, is far better than letting bad data cause a confusing error later. Inside an `except` block, a bare `raise` re-raises the current exception after you've logged it.

                For errors specific to your program, define a **custom exception** by subclassing `Exception`:

                ```python
                class InsufficientBalanceError(Exception):
                    pass
                ```

                Callers can then catch exactly that problem (`except InsufficientBalanceError:`) without accidentally catching unrelated errors. Name custom exceptions with an `Error` suffix, and you can add extra attributes, such as the shortfall amount.
                """,
                """
                class InsufficientBalanceError(Exception):
                    pass

                def withdraw(balance, amount):
                    if amount > balance:
                        raise InsufficientBalanceError(f"Short by Rs {amount - balance}")
                    return balance - amount
                """,
            ),
        ],
        [
            "Syntax errors stop code from running at all; exceptions happen while it runs.",
            "Put risky code in `try` and recovery code in `except`.",
            "Catch specific exceptions; several `except` blocks are checked top to bottom.",
            "`except X as err` gives access to the error message.",
            "`else` runs only when no exception happened; `finally` always runs.",
            "Avoid bare `except:`; use specific exceptions or `except Exception as err` with logging.",
            "`raise` signals an error; subclass `Exception` for custom errors.",
            "Read tracebacks from the bottom: the last line shows the exception type and message.",
        ],
        [
            "Using a bare `except:` that silently hides bugs and even blocks Ctrl+C.",
            "Wrapping a huge block in `try`, so it's unclear which line failed.",
            "Catching an exception and doing nothing (`pass`) without logging it.",
            "Putting success code inside `try` instead of `else`, so its own errors get caught by mistake.",
            "Raising a generic `Exception(\"error\")` with no helpful message or specific type.",
        ],
    ),
    [
        ex(
            "Catching specific exceptions",
            '''
            def to_marks(text):
                try:
                    marks = int(text)
                except ValueError:
                    return f"'{text}' is not a whole number"
                return f"Marks recorded: {marks}"

            for entry in ["87", "ninety", "42.5", " 65 "]:
                print(to_marks(entry))

            prices = {"chai": 10, "samosa": 15}
            try:
                print(prices["dosa"])
            except KeyError as err:
                print("No price for", err)
            ''',
            """
            `int()` raises a `ValueError` for text that isn't a whole number, so the `except` block returns a friendly message instead of crashing. Notice that `" 65 "` works, because `int()` ignores surrounding spaces. Reading a missing dictionary key raises `KeyError`, and `as err` lets us show which key was missing.
            """,
        ),
        ex(
            "Safe division calculator",
            '''
            def safe_divide(a, b):
                try:
                    result = float(a) / float(b)
                except ValueError:
                    return "Error: please enter numbers only"
                except ZeroDivisionError:
                    return "Error: cannot divide by zero"
                else:
                    return f"{a} / {b} = {result:.2f}"
                finally:
                    print(f"  (checked {a!r} and {b!r})")

            for a, b in [("100", "8"), ("50", "0"), ("ten", "2"), ("7.5", "2.5")]:
                print(safe_divide(a, b))
            ''',
            """
            Each kind of failure has its own `except` block with a clear message. The `else` block builds the success message only when the division worked. `finally` runs on every call, whether it succeeded or failed, which is why the "checked" line appears before each result: it runs just before the function actually returns.
            """,
        ),
        ex(
            "Why a bare except is dangerous",
            '''
            def average_bad(marks):
                try:
                    return sum(marks) / len(mark)      # typo: mark instead of marks
                except:                                # catches EVERYTHING
                    return 0

            def average_good(marks):
                try:
                    return sum(marks) / len(marks)
                except ZeroDivisionError:              # only the case we expect
                    return 0

            print("Bad version:", average_bad([80, 90]))        # the typo is hidden!
            print("Good version:", average_good([80, 90]))
            print("Good version, empty list:", average_good([]))
            try:
                average_good(None)
            except Exception as err:
                print("Unexpected problem reported:", type(err).__name__, "-", err)
            ''',
            """
            The bad version has a typo (`len(mark)`) that raises a `NameError`, but the bare `except:` swallows it and quietly returns 0, which is wrong. The good version catches only `ZeroDivisionError` (an empty list) and lets other problems surface. `except Exception as err` at the end shows a responsible catch-all that still reports what went wrong.
            """,
        ),
        ex(
            "raise and a custom exception",
            '''
            class InsufficientBalanceError(Exception):
                """Raised when a withdrawal is larger than the balance."""

            def withdraw(balance, amount):
                if amount <= 0:
                    raise ValueError("Amount must be positive")
                if amount > balance:
                    raise InsufficientBalanceError(f"Short by Rs {amount - balance}")
                return balance - amount

            for amount in [500, 7000, -20]:
                try:
                    left = withdraw(5000, amount)
                    print(f"Withdrew Rs {amount}, balance Rs {left}")
                except InsufficientBalanceError as err:
                    print("Declined:", err)
                except ValueError as err:
                    print("Invalid:", err)
            ''',
            """
            `withdraw` checks its inputs and `raise`s a clear error when a rule is broken. `InsufficientBalanceError` is our own exception, made by subclassing `Exception` (the docstring is enough as its body). The caller catches each problem separately, so the messages are specific and helpful.
            """,
        ),
    ],
    [
        mcq(
            "Which of these is a **syntax error** rather than an exception?",
            ["Missing colon after an if condition", "Dividing by zero", "int('abc')", "Reading a missing dictionary key"],
            "Missing colon after an if condition",
            "Syntax errors stop Python from reading the code at all. The other three are exceptions raised while valid code runs.",
        ),
        mcq(
            "When does the `else` block of a try statement run?",
            ["Only when the try block raised no exception", "Always", "Only when an exception was caught", "Only after finally"],
            "Only when the try block raised no exception",
            "`else` is the success branch. `finally` is the block that always runs.",
        ),
        mcq(
            "Why is a bare `except:` discouraged?",
            [
                "It catches everything, hiding bugs and even Ctrl+C",
                "It is slower than other except blocks",
                "It only catches ValueError",
                "It is a syntax error in Python 3",
            ],
            "It catches everything, hiding bugs and even Ctrl+C",
            "A bare `except:` also catches `NameError` from typos, `KeyboardInterrupt` and `SystemExit`, so real problems disappear silently.",
        ),
        mcq(
            "How do you create your own exception type?",
            ["class MyError(Exception): pass", "def MyError(): raise", "exception MyError:", "MyError = Error()"],
            "class MyError(Exception): pass",
            "Custom exceptions are classes that inherit from `Exception` (or one of its subclasses).",
        ),
        out(
            "What is printed?",
            '''
            try:
                x = int("12")
                y = x / 0
                print("no error")
            except ZeroDivisionError:
                print("caught")
            finally:
                print("finally")
            ''',
            "`int(\"12\")` works, but dividing by zero raises `ZeroDivisionError`, so `no error` is skipped. The `except` prints `caught`, then `finally` always runs.",
        ),
        out(
            "What is the output?",
            '''
            def check(n):
                try:
                    return 10 // n
                except ZeroDivisionError:
                    return -1
                finally:
                    print("checked", n)

            print(check(2), check(0))
            ''',
            "Both calls run their `finally` block (printing the `checked` lines) before returning. The returned values 5 and -1 are then printed together.",
        ),
        out(
            "What does this print?",
            '''
            results = []
            for value in ["5", "x", "0"]:
                try:
                    results.append(10 // int(value))
                except (ValueError, ZeroDivisionError) as err:
                    results.append(type(err).__name__)
            print(results)
            ''',
            "\"5\" gives 2. \"x\" fails in `int()` with ValueError, and \"0\" fails with ZeroDivisionError. One `except` handles both types and records each name.",
        ),
        fill(
            "Fill in the exception raised by `int(\"abc\")`.",
            '''
            try:
                int("abc")
            except ____:
                print("not a number")
            ''',
            "ValueError",
            "`int()` receives a string (the right type) with an invalid value, so it raises `ValueError`.",
        ),
        fill(
            "Fill in the block that always runs, error or not.",
            '''
            try:
                print(10 / 2)
            except ZeroDivisionError:
                print("oops")
            ____:
                print("cleanup")
            ''',
            "finally",
            "`finally` runs after the try (and any except) no matter what happened, so it's used for cleanup.",
        ),
        fill(
            "Fill in the keyword that signals an error when marks are out of range.",
            '''
            def set_marks(m):
                if not 0 <= m <= 100:
                    ____ ValueError("Marks must be 0-100")
                return m

            print(set_marks(88))
            ''',
            "raise",
            "`raise` creates and throws an exception, stopping the function with a clear error message.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between an error and an exception?",
            """
            In everyday Python talk:

            - **Syntax errors** are detected when the code is parsed, before it runs. They must be fixed in the code.
            - **Exceptions** are raised while the program runs (`ZeroDivisionError`, `ValueError`, `FileNotFoundError`) and can be caught and handled with `try`/`except`.

            Technically, all of them are classes in the exception hierarchy under `BaseException`, and `SyntaxError` is itself an exception class, but it occurs at compile time, so ordinary code can't catch it in the same file.

            💡 Interview tip: mention that `SyntaxError` is technically an exception class too; it shows precise knowledge.
            """,
        ),
        iv(
            "basic",
            "Explain try, except, else and finally.",
            """
            - **try**: code that might raise an exception.
            - **except**: runs if a matching exception occurs; there can be several.
            - **else**: runs only if the try block raised **no** exception.
            - **finally**: always runs, for cleanup.

            ```python
            try:
                n = int(text)
            except ValueError:
                n = 0
            else:
                print("valid")
            finally:
                print("done")
            ```

            💡 Interview tip: explain *why* `else` exists: it keeps success code out of the `try`, so its errors aren't caught by mistake.
            """,
        ),
        iv(
            "basic",
            "Can one except block handle multiple exceptions?",
            """
            Yes, list them in a **tuple**:

            ```python
            try:
                value = 10 / int(text)
            except (ValueError, ZeroDivisionError) as err:
                print("Bad input:", err)
            ```

            You can also use several `except` blocks when each exception needs different handling. They're checked top to bottom, so put more specific exceptions before more general ones (`FileNotFoundError` before `OSError`).

            💡 Interview tip: mention the specific-before-general ordering rule; it's a frequent follow-up.
            """,
        ),
        iv(
            "basic",
            "What does the `raise` statement do?",
            """
            `raise` throws an exception, stopping normal execution until an `except` handles it:

            ```python
            if amount <= 0:
                raise ValueError("Amount must be positive")
            ```

            Inside an `except` block, a bare `raise` re-raises the current exception, which is useful after logging. `raise NewError(...) from err` chains a new exception to the original cause.

            💡 Interview tip: mention `raise ... from err`; exception chaining keeps the root cause visible in tracebacks.
            """,
        ),
        iv(
            "intermediate",
            "Why should you avoid a bare `except:`?",
            """
            A bare `except:` catches **every** exception, including:

            - programming bugs such as `NameError` or `AttributeError`, which get hidden instead of fixed,
            - `KeyboardInterrupt` (Ctrl+C) and `SystemExit`, making the program hard to stop.

            Catch the specific exceptions you expect. If you need a catch-all (for example to log errors in a long-running service), use `except Exception as err:` and log `err`, or re-raise.

            💡 Interview tip: say "errors should never pass silently" from the Zen of Python; it frames the answer perfectly.
            """,
        ),
        iv(
            "intermediate",
            "How do you create a custom exception, and why would you?",
            """
            Subclass `Exception` (or a more specific built-in):

            ```python
            class InsufficientBalanceError(Exception):
                def __init__(self, shortfall):
                    super().__init__(f"Short by Rs {shortfall}")
                    self.shortfall = shortfall
            ```

            Custom exceptions make errors **meaningful** for your domain, let callers catch exactly the case they care about, and can carry extra data (such as `shortfall`). Libraries often define a base `AppError` with more specific subclasses.

            💡 Interview tip: mention a base exception class for your package; it lets users catch all your library's errors at once.
            """,
        ),
        iv(
            "intermediate",
            "Does `finally` run if the try block contains a `return`?",
            """
            Yes. `finally` runs **before** the function actually returns:

            ```python
            def f():
                try:
                    return "from try"
                finally:
                    print("cleanup")   # printed first
            ```

            A `return` **inside** `finally` would override the try's return value and even swallow an exception, which is why returning from `finally` is considered bad practice (Python 3.14 even warns about it).

            💡 Interview tip: the "return in finally swallows exceptions" gotcha is an advanced point that impresses.
            """,
        ),
        iv(
            "intermediate",
            "What is the 'EAFP vs LBYL' idea in Python?",
            """
            - **LBYL** ("Look Before You Leap"): check first, then act: `if key in d: value = d[key]`.
            - **EAFP** ("Easier to Ask Forgiveness than Permission"): try it and handle failure: `try: value = d[key] except KeyError: ...`.

            Python culture favours **EAFP**: it's often faster when failures are rare and it avoids race conditions (for example, a file deleted between the existence check and the open). Use LBYL when failure is common or a check is much cheaper and clearer.

            💡 Interview tip: the file-existence race condition is the strongest argument for EAFP; mention it.
            """,
        ),
        iv(
            "advanced",
            "Describe Python's exception hierarchy.",
            """
            Every exception inherits from **`BaseException`**:

            - `BaseException`
              - `SystemExit`, `KeyboardInterrupt`, `GeneratorExit` (not meant to be caught normally)
              - `Exception`, the base for everything you usually handle
                - `ArithmeticError` → `ZeroDivisionError`, `OverflowError`
                - `LookupError` → `KeyError`, `IndexError`
                - `OSError` → `FileNotFoundError`, `PermissionError`
                - `ValueError`, `TypeError`, `AttributeError`, `NameError`, ...

            Catching a parent catches all its children (`except LookupError` covers both `KeyError` and `IndexError`). That's why custom exceptions should inherit from `Exception`, not `BaseException`.

            💡 Interview tip: explaining why `KeyboardInterrupt` sits outside `Exception` shows real understanding.
            """,
        ),
        iv(
            "advanced",
            "What are exception groups and `except*`?",
            """
            Python 3.11 added **`ExceptionGroup`**, which bundles several unrelated exceptions raised together, typically from concurrent tasks (`asyncio.TaskGroup`). The **`except*`** syntax handles each type inside the group:

            ```python
            try:
                raise ExceptionGroup("batch", [ValueError("bad"), KeyError("k")])
            except* ValueError as eg:
                print("value errors:", eg.exceptions)
            except* KeyError as eg:
                print("key errors:", eg.exceptions)
            ```

            Several `except*` blocks can run for one group, unlike ordinary `except`, where only the first match runs.

            💡 Interview tip: linking it to `asyncio.TaskGroup` shows you follow modern concurrent Python.
            """,
        ),
    ],
    [
        prob(
            "exc-safe-int",
            "Safe integer conversion",
            "easy",
            """
            Write `safe_int(text, default=0)` that returns `int(text)`, or `default` if the conversion raises a `ValueError`.

            **Examples:** `safe_int("42")` returns `42`; `safe_int("abc")` returns `0`; `safe_int("x", -1)` returns `-1`.
            """,
            "safe_int",
            '''
            def safe_int(text, default=0):
                """Return int(text), or default if it isn't a whole number."""
                return int(text)
            ''',
            [
                ('("42",)', "42"),
                ('("abc",)', "0"),
                ('("x", -1)', "-1"),
                ('(" -7 ",)', "-7"),
                ('("3.5", 99)', "99"),
            ],
            [
                "Put `return int(text)` inside a `try` block.",
                "In `except ValueError:`, return the default.",
            ],
            '''
            def safe_int(text, default=0):
                """Return int(text), or default if it isn't a whole number."""
                try:
                    return int(text)
                except ValueError:          # only the failure we expect
                    return default
            ''',
        ),
        prob(
            "exc-divide-all",
            "Divide with error reports",
            "medium",
            """
            Write `divide_all(pairs)` that divides each `(a, b)` pair and returns a list of results: the quotient rounded to 2 places, or the **name** of the exception if it failed (`"ZeroDivisionError"`, `"TypeError"`).

            **Example:** `divide_all([(10, 4), (5, 0), ("6", 2)])` returns `[2.5, "ZeroDivisionError", "TypeError"]`.
            """,
            "divide_all",
            '''
            def divide_all(pairs):
                """Return a / b rounded to 2 places, or the exception name, for each pair."""
                return [round(a / b, 2) for a, b in pairs]
            ''',
            [
                ("([(10, 4), (5, 0), ('6', 2)],)", "[2.5, 'ZeroDivisionError', 'TypeError']"),
                ("([(9, 3)],)", "[3.0]"),
                ("([],)", "[]"),
                ("([(1, 3), (2, 3)],)", "[0.33, 0.67]"),
                ("([(None, 1), (0, 0), (7, -2)],)", "['TypeError', 'ZeroDivisionError', -3.5]"),
            ],
            [
                "Loop over the pairs and put the division inside `try`.",
                "Catch `(ZeroDivisionError, TypeError) as err` and append `type(err).__name__`.",
            ],
            '''
            def divide_all(pairs):
                """Return a / b rounded to 2 places, or the exception name, for each pair."""
                results = []
                for a, b in pairs:
                    try:
                        results.append(round(a / b, 2))
                    except (ZeroDivisionError, TypeError) as err:
                        results.append(type(err).__name__)   # report which error happened
                return results
            ''',
        ),
        prob(
            "exc-custom-validation",
            "Validate a form with custom exceptions",
            "hard",
            """
            Define a custom exception `InvalidFormError(Exception)`. Write `validate(form)` that checks a dictionary and **raises** `InvalidFormError` with these exact messages (checked in this order):

            1. missing `"name"` key or empty name → `"name is required"`
            2. `"age"` missing or not an `int` → `"age must be a number"`
            3. age outside 16-100 → `"age must be between 16 and 100"`

            If everything is fine, return `"ok"`. `check(form)` calls `validate` and returns `"ok"` or the error message caught from `InvalidFormError`.

            **Example:** `check({"name": "Asha", "age": 15})` returns `"age must be between 16 and 100"`.
            """,
            "check",
            '''
            class InvalidFormError(Exception):
                """Raised when a form field is invalid."""


            def validate(form):
                """Raise InvalidFormError for the first problem found; return 'ok' otherwise."""
                return "ok"


            def check(form):
                try:
                    return validate(form)
                except InvalidFormError as err:
                    return str(err)
            ''',
            [
                ('({"name": "Asha", "age": 15},)', "'age must be between 16 and 100'"),
                ('({"name": "Ravi", "age": 21},)', "'ok'"),
                ("({},)", "'name is required'"),
                ('({"name": "Zoya", "age": "20"},)', "'age must be a number'"),
                ('({"name": "", "age": 30},)', "'name is required'"),
            ],
            [
                "Use `form.get(\"name\")` so a missing key gives `None`; `if not ...:` covers missing and empty.",
                "`isinstance(age, int)` checks the type; raise with `raise InvalidFormError(\"...\")`.",
            ],
            '''
            class InvalidFormError(Exception):
                """Raised when a form field is invalid."""


            def validate(form):
                """Raise InvalidFormError for the first problem found; return 'ok' otherwise."""
                if not form.get("name"):                       # missing or empty
                    raise InvalidFormError("name is required")
                age = form.get("age")
                if not isinstance(age, int):
                    raise InvalidFormError("age must be a number")
                if not 16 <= age <= 100:
                    raise InvalidFormError("age must be between 16 and 100")
                return "ok"


            def check(form):
                try:
                    return validate(form)
                except InvalidFormError as err:
                    return str(err)
            ''',
        ),
    ],
    [
        "Seeing a traceback? Paste the last line and I'll help you decode the exception.",
        "Not sure which exception to catch? Show me the risky line and I'll hint.",
        "Ask me why a bare except is risky and what to write instead.",
        "Want your own exception class? I can guide you through subclassing Exception.",
    ],
)
