"""Unit I, topic 5: Control statements (break, continue, pass, loop else)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        Loops normally run every round from start to finish. **Control statements** let you change that: `break` leaves the loop early, `continue` skips the rest of the current round, and `pass` is a placeholder that does nothing. Python also adds a rare but handy `else` block on loops for "finished without breaking".
        """,
        [
            sec(
                "break: leave the loop now",
                """
                `break` stops the loop **immediately**, even if there are items left or the `while` condition is still true. Python jumps to the first line after the loop.

                Use it when you're **searching** and have found what you need: the first student who scored 100, the first free seat in a train coach, the correct password. There's no point checking the remaining items.

                `break` almost always sits inside an `if`, because breaking on the very first round unconditionally would make the loop pointless. In nested loops, `break` exits **only the innermost** loop that contains it; the outer loop carries on with its next round.
                """,
                """
                for item in items:
                    if found_what_we_need:
                        break          # jump out of the loop
                    keep_searching()
                after_the_loop()
                """,
                """
                flowchart TD
                    A[Next item] --> B{break condition?}
                    B -- Yes --> E[Exit loop]
                    B -- No --> C[Rest of the body]
                    C --> D{More items?}
                    D -- Yes --> A
                    D -- No --> E
                """,
            ),
            sec(
                "continue: skip to the next round",
                """
                `continue` abandons the **current round only**. Python skips the remaining lines of the body and moves to the next item (or, in a `while` loop, re-checks the condition).

                It's perfect for **filtering**: skip absent students, skip odd numbers, skip blank lines in a file. Placing the "skip" check at the top of the body with `continue` keeps the main logic unindented and easy to read.

                Be careful in `while` loops: if the line that updates your counter comes **after** the `continue`, it gets skipped too, and the loop never ends. Update the counter before you `continue`.
                """,
                """
                for n in range(1, 11):
                    if n % 2 == 1:
                        continue       # skip odd numbers
                    print(n)           # only even numbers reach here
                """,
            ),
            sec(
                "pass: a placeholder that does nothing",
                """
                Python doesn't allow an **empty block**. Every `if`, loop, function or class needs at least one statement inside it. `pass` is that statement: it does nothing at all.

                Use it while you're **sketching** a program: write the structure first and fill in the details later. It's also used for an intentionally empty `except` block (though you should usually at least log the error) and for minimal classes.

                Don't confuse it with the other two: `pass` has **no effect on the loop's flow**. The line after `pass` still runs and the loop continues normally. `continue` skips the rest of the round, and `break` ends the loop.
                """,
                """
                def calculate_gst(amount):
                    pass              # TODO: write this tomorrow

                for n in range(3):
                    if n == 1:
                        pass          # nothing special yet
                    print(n)          # still prints 0, 1, 2
                """,
            ),
            sec(
                "The loop else clause",
                """
                Both `for` and `while` loops can have an `else` block. It runs **only if the loop ended normally**, meaning it ran out of items or its condition became false. If the loop was stopped by `break`, the `else` is **skipped**.

                Read it as "**no break**". It removes the need for an extra flag variable in search loops:

                - `for` each item → if it's the one you want, report it and `break`
                - `else` → "not found"

                The classic example is primality: try every divisor; if one divides the number, it isn't prime (`break`); if the loop finishes without finding one, the `else` declares it prime. Many developers never use loop `else`, so add a short comment when you do.
                """,
                """
                for d in range(2, n):
                    if n % d == 0:
                        print("not prime")
                        break
                else:                  # runs only when no break happened
                    print("prime")
                """,
            ),
        ],
        [
            "`break` exits the innermost loop immediately.",
            "`continue` skips the rest of the current round and moves to the next one.",
            "`pass` does nothing; it fills a block that must not be empty.",
            "A loop's `else` runs only when the loop finishes without `break`.",
            "In `while` loops, update the counter before any `continue`, or the loop may never end.",
            "Search loops use `break` for found and `else` for not found.",
        ],
        [
            "Putting `continue` before the counter update in a `while` loop, which creates an infinite loop.",
            "Expecting `break` in an inner loop to stop the outer loop as well.",
            "Using `pass` when you meant `continue`, then wondering why the rest of the body still runs.",
            "Indenting the loop's `else` so it lines up with an `if` inside the loop instead of with the `for`.",
        ],
    ),
    [
        ex(
            "Find the first century with break",
            '''
            scores = [45, 78, 12, 104, 66, 131]

            for position, runs in enumerate(scores, start=1):
                print(f"Checking innings {position}: {runs} runs")
                if runs >= 100:
                    print(f"First century in innings {position}!")
                    break

            print("Search finished")
            ''',
            """
            The loop checks each innings in turn. At innings 4 (104 runs) the condition is true, so it prints the message and `break` stops the loop. Innings 5 and 6 are never checked, which is why their "Checking" lines don't appear. `enumerate(..., start=1)` gives us the position along with each score.
            """,
        ),
        ex(
            "Skip odd numbers and absent students with continue",
            '''
            even_total = 0
            for n in range(1, 11):
                if n % 2 == 1:
                    continue           # odd: skip the rest
                even_total += n
            print("Sum of even numbers 1-10:", even_total)

            attendance = {"Asha": 92, "Ravi": None, "Meena": 85, "Kabir": None}
            for name, marks in attendance.items():
                if marks is None:
                    print(f"{name} was absent, skipping")
                    continue
                print(f"{name} scored {marks}")
            ''',
            """
            For odd numbers, `continue` jumps straight to the next number, so `even_total += n` only runs for 2, 4, 6, 8 and 10 (total 30). In the second loop, absent students have `None` as marks; we print a note and `continue`, so the "scored" line runs only for students who were present.
            """,
        ),
        ex(
            "First prime after a number (break + loop else)",
            '''
            def is_prime(n):
                if n < 2:
                    return False
                for d in range(2, int(n ** 0.5) + 1):
                    if n % d == 0:
                        break              # found a divisor: not prime
                else:
                    return True            # no break: no divisor found
                return False

            start = 90
            candidate = start + 1
            while not is_prime(candidate):
                candidate += 1
            print(f"First prime after {start} is {candidate}")
            print([n for n in range(2, 30) if is_prime(n)])
            ''',
            """
            Inside `is_prime`, the `for` loop tries divisors up to the square root. Finding one triggers `break`, so the `else` is skipped and the function returns `False`. If the loop finishes without breaking, the `else` runs and returns `True`. The `while` loop then keeps trying 91, 92, ... until it reaches the first prime, 97.
            """,
        ),
        ex(
            "pass as a placeholder",
            '''
            def apply_discount(price):
                pass        # to be written later; returns None for now

            print("Discount result:", apply_discount(500))

            for month in ["Jan", "Feb", "Mar"]:
                if month == "Feb":
                    pass    # no special rule for February yet
                print("Processing", month)

            class Coupon:
                pass        # an empty class is still valid

            print("Coupon object created:", type(Coupon()).__name__)
            ''',
            """
            `pass` lets us write a function, an `if` block and a class that do nothing yet, without a syntax error. A function whose body is only `pass` returns `None`. Notice that for February the loop still prints "Processing Feb": `pass` doesn't skip anything, unlike `continue`.
            """,
        ),
    ],
    [
        mcq(
            "What does `continue` do inside a loop?",
            [
                "Skips the rest of the current round and starts the next one",
                "Ends the loop immediately",
                "Does nothing at all",
                "Restarts the loop from the first item",
            ],
            "Skips the rest of the current round and starts the next one",
            "`continue` abandons only the current round. `break` ends the loop and `pass` does nothing.",
        ),
        mcq(
            "When does the `else` block of a `for` loop run?",
            [
                "When the loop finishes without hitting break",
                "When the loop hits break",
                "Only when the list is empty",
                "Before the loop starts",
            ],
            "When the loop finishes without hitting break",
            "Loop `else` means \"no break\". It runs after a normal finish, which includes an empty list, and is skipped when `break` stops the loop.",
        ),
        mcq(
            "In nested loops, a `break` inside the inner loop...",
            [
                "exits only the inner loop",
                "exits both loops",
                "exits the whole program",
                "is a syntax error",
            ],
            "exits only the inner loop",
            "`break` affects only the innermost loop that contains it. The outer loop continues with its next round.",
        ),
        mcq(
            "Why does Python need the `pass` statement?",
            [
                "Because a block can't be empty",
                "To make loops run faster",
                "To skip a loop round",
                "To end a function",
            ],
            "Because a block can't be empty",
            "Python's grammar requires at least one statement inside every block. `pass` is a statement that does nothing.",
        ),
        out(
            "What is printed?",
            '''
            result = []
            for i in range(1, 6):
                if i == 4:
                    break
                result.append(i)
            print(result)
            ''',
            "1, 2 and 3 are appended. When `i` becomes 4, `break` stops the loop before `append`, so 4 and 5 never get in.",
        ),
        out(
            "What is the output?",
            '''
            total = 0
            for n in range(1, 8):
                if n % 3 == 0:
                    continue
                total += n
            print(total)
            ''',
            "3 and 6 are skipped by `continue`. The sum is 1 + 2 + 4 + 5 + 7 = 19.",
        ),
        out(
            "What does this print?",
            '''
            for word in ["tea", "coffee", "juice"]:
                if word == "milk":
                    print("found")
                    break
            else:
                print("not found")
            ''',
            "`\"milk\"` isn't in the list, so `break` never runs. The loop finishes normally and its `else` prints `not found`.",
        ),
        fill(
            "Fill in the statement that stops the loop once the target is found.",
            '''
            seats = ["taken", "taken", "free", "free"]
            for number, seat in enumerate(seats, start=1):
                if seat == "free":
                    print("First free seat:", number)
                    ____
            ''',
            "break",
            "Once the first free seat is found there's no need to keep looking, so `break` ends the loop.",
        ),
        fill(
            "Fill in the statement so negative numbers are skipped and only positive ones are added.",
            '''
            total = 0
            for n in [5, -2, 8, -1, 3]:
                if n < 0:
                    ____
                total += n
            print(total)
            ''',
            "continue",
            "`continue` skips the `total += n` line for negative numbers, so only 5, 8 and 3 are added (16).",
        ),
        fill(
            "Fill in the statement that lets this empty function run without an error.",
            '''
            def send_report():
                ____

            send_report()
            print("ok")
            ''',
            "pass",
            "A function body can't be empty. `pass` is a do-nothing statement that keeps the syntax valid.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between break, continue and pass?",
            """
            - **break** ends the innermost loop immediately; execution resumes after the loop.
            - **continue** skips the rest of the current round and moves to the next round.
            - **pass** does nothing. It's a placeholder where a statement is required; the code after it still runs.

            ```python
            for n in range(5):
                if n == 1: continue   # skip 1
                if n == 3: break      # stop at 3
                print(n)              # prints 0, 2
            ```

            💡 Interview tip: a three-line demo like this answers the question faster than definitions alone.
            """,
        ),
        iv(
            "basic",
            "Can you use break and continue in a while loop?",
            """
            Yes, both work in `while` loops exactly as in `for` loops. A common pattern is an intentional `while True:` loop that exits with `break`:

            ```python
            while True:
                cmd = get_next_command()
                if cmd == "quit":
                    break
            ```

            With `continue` in a `while` loop, make sure the variable in the condition is updated **before** the `continue`; otherwise the loop may never end.

            💡 Interview tip: mentioning the "update before continue" trap shows you've debugged a real infinite loop.
            """,
        ),
        iv(
            "basic",
            "Where is pass used apart from loops?",
            """
            `pass` can fill any block that must contain a statement:

            - empty **functions** while prototyping: `def todo(): pass`
            - empty **classes**: `class MyError(Exception): pass`
            - an `except` block that intentionally ignores an error (use sparingly and comment why)
            - abstract or placeholder branches in `if`/`elif`

            `...` (the Ellipsis) is often used the same way in stubs.

            💡 Interview tip: the custom-exception example `class MyError(Exception): pass` is the most common real use of `pass`.
            """,
        ),
        iv(
            "basic",
            "What happens to a loop's else block when the loop body never runs?",
            """
            The `else` **still runs**. An empty iterable (or a `while` whose condition is false from the start) counts as finishing normally, because no `break` happened.

            ```python
            for x in []:
                break
            else:
                print("else runs")   # printed
            ```

            So loop `else` means "no break", not "the loop ran at least once".

            💡 Interview tip: this edge case catches many people; stating it shows you know the exact rule.
            """,
        ),
        iv(
            "intermediate",
            "How do you break out of nested loops in Python?",
            """
            Python has no labelled `break`. Common options:

            1. Put the loops in a **function** and `return` from it (the cleanest way).
            2. Use a **flag** variable that the outer loop checks.
            3. Use the inner loop's `else` with `continue`, then `break` the outer loop.
            4. Flatten the loops with `itertools.product` and use a single `break`.

            ```python
            def find(grid, target):
                for r, row in enumerate(grid):
                    for c, val in enumerate(row):
                        if val == target:
                            return r, c
            ```

            💡 Interview tip: lead with the function-and-`return` approach; interviewers consider it the most readable.
            """,
        ),
        iv(
            "intermediate",
            "Write a search loop that prints 'not found' without using a flag variable.",
            """
            Use the loop's `else` clause, which runs only if no `break` happened:

            ```python
            roll_numbers = [101, 104, 109]
            target = 105
            for r in roll_numbers:
                if r == target:
                    print("found")
                    break
            else:
                print("not found")
            ```

            This replaces the classic `found = False ... if not found:` pattern with less code and no extra variable.

            💡 Interview tip: also mention `if target in roll_numbers:` for this simple case; loop `else` shines when the check is more complex.
            """,
        ),
        iv(
            "intermediate",
            "Is using break considered bad practice?",
            """
            No. `break` is a normal, readable way to stop a loop once its job is done, and searching with `break` avoids pointless work. Problems appear only when a loop has **many** `break`s and `continue`s, which makes the flow hard to follow. Then it's better to move the loop into a function with clear `return`s, or to express the logic with built-ins such as `any()`, `all()` or `next()`:

            ```python
            first_big = next((x for x in data if x > 100), None)
            ```

            💡 Interview tip: showing the `next(...)` alternative proves you know idiomatic Python, not just loop syntax.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `pass` and `...` (Ellipsis)?",
            """
            Both can fill an empty block, so `def f(): ...` and `def f(): pass` behave the same. The difference is meaning and type:

            - `pass` is a **statement** that means "do nothing here".
            - `...` is an **object** (`Ellipsis`) that is often used to mean "not implemented yet", especially in type stubs and abstract methods. It also has real uses in NumPy slicing (`arr[..., 0]`).

            💡 Interview tip: mention `.pyi` stub files and NumPy; it shows breadth beyond beginner Python.
            """,
        ),
        iv(
            "advanced",
            "How does `try/finally` interact with break and continue?",
            """
            A `finally` block **always** runs, even when `break` or `continue` leaves the `try` block:

            ```python
            for i in range(3):
                try:
                    if i == 1:
                        break
                finally:
                    print("cleanup", i)   # prints for i = 0 and i = 1
            ```

            This is why `finally` (or a `with` block) is used to release resources such as files and locks inside loops. Since Python 3.8, `continue` is also allowed inside `finally`.

            💡 Interview tip: say "finally runs on break, continue and return"; it's a precise answer interviewers look for.
            """,
        ),
        iv(
            "advanced",
            "How would you rewrite a loop that uses break to find the first match in a more Pythonic way?",
            """
            Use `next()` with a **generator expression** and a default:

            ```python
            marks = [42, 67, 91, 88]
            first_distinction = next((m for m in marks if m >= 75), None)
            ```

            The generator is **lazy**: it stops at the first match, just like `break`, so it's equally efficient. For yes/no questions use `any()` (stops at the first `True`) or `all()` (stops at the first `False`).

            💡 Interview tip: mention that `any()`/`all()` short-circuit; it connects control flow to performance.
            """,
        ),
    ],
    [
        prob(
            "ctrl-first-negative",
            "First negative number",
            "easy",
            """
            Write `first_negative(numbers)` that returns the **first** negative number in the list, or `None` if there isn't one. Stop looking as soon as you find it.

            **Example:** `first_negative([4, 7, -2, 9, -5])` returns `-2`.
            """,
            "first_negative",
            '''
            def first_negative(numbers):
                """Return the first negative number, or None."""
                return None
            ''',
            [
                ("([4, 7, -2, 9, -5],)", "-2"),
                ("([1, 2, 3],)", "None"),
                ("([],)", "None"),
                ("([-8],)", "-8"),
                ("([0, 0, -1],)", "-1"),
            ],
            [
                "Loop over the list and check `if n < 0:`.",
                "`return n` inside the loop stops it immediately, just like `break`.",
            ],
            '''
            def first_negative(numbers):
                """Return the first negative number, or None."""
                for n in numbers:
                    if n < 0:
                        return n      # stop at the first match
                return None           # loop finished: none found
            ''',
        ),
        prob(
            "ctrl-sum-until-zero",
            "Sum until zero",
            "medium",
            """
            Write `sum_until_zero(numbers)` that adds up the numbers from the start of the list, **skipping negative numbers**, and **stops** at the first `0` (which is not added).

            **Example:** `sum_until_zero([5, -3, 8, 0, 10])` returns `13` (5 + 8; -3 is skipped and 10 comes after the 0).
            """,
            "sum_until_zero",
            '''
            def sum_until_zero(numbers):
                """Add non-negative numbers until the first 0."""
                return sum(numbers)
            ''',
            [
                ("([5, -3, 8, 0, 10],)", "13"),
                ("([1, 2, 3],)", "6"),
                ("([],)", "0"),
                ("([0, 5, 5],)", "0"),
                ("([-1, -2, 4, -5, 0],)", "4"),
            ],
            [
                "Use `break` when you see 0 and `continue` when the number is negative.",
                "Check for 0 before adding, otherwise you'd add it first.",
            ],
            '''
            def sum_until_zero(numbers):
                """Add non-negative numbers until the first 0."""
                total = 0
                for n in numbers:
                    if n == 0:
                        break          # stop completely at the first zero
                    if n < 0:
                        continue       # skip negatives
                    total += n
                return total
            ''',
        ),
        prob(
            "ctrl-next-prime",
            "Next prime number",
            "hard",
            """
            Write `next_prime(n)` that returns the smallest prime number **greater than** `n`.

            **Examples:** `next_prime(10)` returns `11`, `next_prime(13)` returns `17`, `next_prime(-5)` returns `2`.
            """,
            "next_prime",
            '''
            def next_prime(n):
                """Return the smallest prime greater than n."""
                return n + 1
            ''',
            [
                ("(10,)", "11"),
                ("(13,)", "17"),
                ("(-5,)", "2"),
                ("(1,)", "2"),
                ("(7919,)", "7927"),
            ],
            [
                "Write a helper that tests one number using a `for` loop with `break` and a loop `else`.",
                "Start at `max(n + 1, 2)` and keep increasing until the helper says it's prime.",
            ],
            '''
            def next_prime(n):
                """Return the smallest prime greater than n."""

                def is_prime(k):
                    for d in range(2, int(k ** 0.5) + 1):
                        if k % d == 0:
                            break          # divisor found
                    else:
                        return k >= 2      # no divisor: prime (if at least 2)
                    return False

                candidate = max(n + 1, 2)
                while not is_prime(candidate):
                    candidate += 1
                return candidate
            ''',
        ),
    ],
    [
        "Is your while loop stuck? Ask me to check whether `continue` skips your counter update.",
        "Not sure if you need break or continue? Describe what should happen and I'll hint which one.",
        "Ask me when a loop's else block runs; I'll walk you through two quick experiments.",
        "Paste a nested loop and I'll help you find a clean way to exit both loops.",
    ],
)
