"""Unit I, topic 8: Tuples."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        A **tuple** is an ordered collection that **cannot be changed** after it's created. Use it for fixed records: a date `(26, 1, 1950)`, GPS coordinates, an RGB colour or a student's `(name, roll, marks)`. Tuples are lighter than lists, safe to share, and they let functions return several values at once.
        """,
        [
            sec(
                "Creating tuples",
                """
                Write a tuple with **parentheses** and commas: `point = (3, 4)`. Strictly speaking it's the **comma** that makes a tuple, so `point = 3, 4` works too.

                Two special cases:

                - **Empty tuple**: `()` or `tuple()`.
                - **One element**: you need a trailing comma, `(5,)`. Without it, `(5)` is just the number 5 in brackets, an `int`.

                `tuple(iterable)` converts a list or a string: `tuple("abc")` gives `('a', 'b', 'c')`. A tuple can hold mixed types and even lists, though a tuple containing a list isn't fully frozen, because the list inside can still change.
                """,
                """
                empty = ()
                single = (5,)        # tuple with one item
                not_tuple = (5)      # just the int 5
                student = ("Asha", 101, 88.5)
                rgb = 255, 128, 0    # parentheses are optional
                """,
            ),
            sec(
                "Accessing items and immutability",
                """
                Tuples support everything that *reads* a sequence: indexing (`t[0]`, `t[-1]`), slicing (`t[1:3]` returns a new tuple), `len()`, `in`, looping, `min()`, `max()` and `sum()`. `+` joins tuples and `*` repeats them, always producing a **new** tuple.

                What tuples **don't** allow is change: `t[0] = 9`, `t.append(...)` and `del t[0]` all fail with a `TypeError` or `AttributeError`. To "update" a tuple, build a new one, for example `t = t[:1] + (9,) + t[2:]`, or convert it to a list, change it and convert it back.

                Immutability is a feature: data that shouldn't change, such as a date of birth, can't be modified by accident anywhere in the program.
                """,
                """
                dob = (15, 8, 1947)
                dob[0]           # 15
                dob[1:]          # (8, 1947)
                # dob[0] = 16    -> TypeError
                new = (16,) + dob[1:]   # (16, 8, 1947)
                """,
            ),
            sec(
                "Packing and unpacking",
                """
                **Packing** puts several values into one tuple: `record = "Ravi", 21, "Pune"`. **Unpacking** does the reverse, assigning each item to its own variable in one line:

                `name, age, city = record`

                The number of variables must match the number of items, or you get a `ValueError`. Two handy extras:

                - **Star unpacking** collects the rest: `first, *rest = (1, 2, 3, 4)` gives `first = 1` and `rest = [2, 3, 4]`.
                - Use `_` for values you don't need: `name, _, city = record`.

                Swapping two variables, `a, b = b, a`, is packing and unpacking working together. Unpacking also works in `for` loops: `for name, marks in pairs:`.
                """,
                """
                record = "Ravi", 21, "Pune"     # packing
                name, age, city = record        # unpacking
                first, *rest = (10, 20, 30, 40) # first=10, rest=[20, 30, 40]
                a, b = 1, 2
                a, b = b, a                     # swap
                """,
            ),
            sec(
                "Methods and returning multiple values",
                """
                Because they can't change, tuples have only two methods:

                - `count(x)`: how many times `x` appears
                - `index(x)`: position of the first `x` (ValueError if missing)

                The most common everyday use of tuples is **returning several values from a function**. `return total, average` actually returns one tuple, and the caller unpacks it:

                `total, avg = summary(marks)`

                Built-ins do this too: `divmod(17, 5)` returns `(3, 2)`, and `enumerate()` and `zip()` produce tuples in loops. Tuples can also be **dictionary keys** (lists can't), for example `{(19.07, 72.87): "Mumbai"}`.
                """,
                """
                def summary(marks):
                    total = sum(marks)
                    return total, total / len(marks)   # returns a tuple

                total, avg = summary([70, 80, 90])
                q, r = divmod(17, 5)                   # (3, 2)
                (1, 2, 2, 3).count(2)                  # 2
                """,
            ),
        ],
        [
            "Tuples are ordered and immutable, written with `( )` and commas.",
            "A one-item tuple needs a trailing comma: `(5,)`.",
            "Indexing, slicing, `len`, `in` and loops work just like lists.",
            "Unpacking assigns items to variables: `name, age = (\"Asha\", 21)`.",
            "`*rest` in unpacking collects the remaining items into a list.",
            "Functions return multiple values as a tuple; the caller unpacks it.",
            "Tuples have only `count()` and `index()`, and can be dictionary keys.",
        ],
        [
            "Writing `(5)` and expecting a tuple; it's just the int 5. Use `(5,)`.",
            "Trying `t.append(x)` or `t[0] = x`; tuples can't change.",
            "Unpacking with the wrong number of variables, which raises `ValueError`.",
            "Assuming a tuple containing a list is fully frozen; the inner list can still change.",
        ],
    ),
    [
        ex(
            "Creating and reading tuples",
            '''
            republic_day = (26, 1, 1950)
            single = ("only",)
            not_a_tuple = ("only")

            print("Day:", republic_day[0], "| Year:", republic_day[-1])
            print("Month and year:", republic_day[1:])
            print("Length:", len(republic_day))
            print(type(single).__name__, type(not_a_tuple).__name__)
            print("Joined:", republic_day + (11, 0))
            print("1950 in tuple?", 1950 in republic_day)
            ''',
            """
            Reading works exactly as with lists: indexing, negative indexing, slicing (which returns a new tuple) and `len`. The trailing comma in `("only",)` makes a real tuple, while `("only")` is just a string in brackets. `+` creates a new, longer tuple; the original is unchanged.
            """,
        ),
        ex(
            "Immutability: tuples can't change",
            '''
            coords = (19.07, 72.87)       # Mumbai latitude, longitude

            try:
                coords[0] = 28.61
            except TypeError as err:
                print("Error:", err)

            updated = (28.61,) + coords[1:]   # build a new tuple instead
            print("Original:", coords)
            print("Updated: ", updated)

            as_list = list(coords)
            as_list.append(10.5)
            print("Via a list:", tuple(as_list))
            ''',
            """
            Assigning to `coords[0]` raises a `TypeError`, which we catch to show the message. To get a modified version we build a **new** tuple from pieces, or convert to a list, change it and convert back with `tuple()`. The original `coords` stays exactly as it was.
            """,
        ),
        ex(
            "Packing, unpacking and swapping",
            '''
            student = "Meena", 102, "BCA", 91.5      # packing
            name, roll, course, marks = student     # unpacking
            print(f"{name} (roll {roll}) - {course}: {marks}")

            topper, *others = ("Asha", "Ravi", "Kabir", "Zoya")
            print("Topper:", topper, "| Others:", others)

            a, b = 5, 9
            a, b = b, a
            print("After swap: a =", a, ", b =", b)

            for city, temp in [("Delhi", 41), ("Shimla", 22)]:
                print(f"{city}: {temp} degrees C")
            ''',
            """
            Listing values with commas packs them into a tuple, and putting several names on the left unpacks it. `*others` gathers every remaining item into a list. The swap `a, b = b, a` builds a tuple `(9, 5)` and unpacks it straight back. Unpacking also works in the `for` line, naming each part of every pair.
            """,
        ),
        ex(
            "Returning multiple values from a function",
            '''
            def marks_report(marks):
                highest = max(marks)
                lowest = min(marks)
                average = round(sum(marks) / len(marks), 1)
                return highest, lowest, average     # one tuple

            result = marks_report([72, 88, 95, 61, 79])
            print("Returned:", result, type(result).__name__)

            hi, lo, avg = marks_report([72, 88, 95, 61, 79])
            print(f"Highest {hi}, lowest {lo}, average {avg}")

            hours, minutes = divmod(200, 60)
            print(f"200 minutes = {hours} h {minutes} min")
            print("Count of 88:", (88, 72, 88).count(88))
            ''',
            """
            `return highest, lowest, average` packs three values into a single tuple. The caller can keep the tuple or unpack it straight into three variables. The built-in `divmod` returns a `(quotient, remainder)` tuple in the same way, and `count()` is one of the two tuple methods.
            """,
        ),
    ],
    [
        mcq(
            "Which of these creates a tuple with one element?",
            ["(7,)", "(7)", "[7]", "tuple(7)"],
            "(7,)",
            "The trailing comma makes it a tuple. `(7)` is just the int 7, `[7]` is a list, and `tuple(7)` fails because 7 isn't iterable.",
        ),
        mcq(
            "What happens when you run `t = (1, 2, 3); t[1] = 5`?",
            ["TypeError", "t becomes (1, 5, 3)", "t becomes (5, 2, 3)", "Nothing happens"],
            "TypeError",
            "Tuples are immutable, so item assignment raises a `TypeError`: 'tuple' object does not support item assignment.",
        ),
        mcq(
            "Why can a tuple be used as a dictionary key but a list can't?",
            ["Tuples are immutable and hashable", "Tuples are faster to print", "Lists can't hold numbers", "Dictionaries only accept strings"],
            "Tuples are immutable and hashable",
            "Dictionary keys must be hashable, and their hash must never change. Lists can change, so they aren't hashable.",
        ),
        mcq(
            "After `first, *rest = (4, 5, 6, 7)`, what is `rest`?",
            ["[5, 6, 7]", "(5, 6, 7)", "7", "[4, 5, 6]"],
            "[5, 6, 7]",
            "Star unpacking always collects the remaining items into a **list**, even when unpacking a tuple.",
        ),
        out(
            "What is printed?",
            '''
            t = (10, 20, 30, 40)
            print(t[1:3], t[-1], len(t * 2))
            ''',
            "The slice gives a new tuple `(20, 30)`, the last item is 40, and `t * 2` repeats the tuple, giving 8 items.",
        ),
        out(
            "What is the output?",
            '''
            def min_max(nums):
                return min(nums), max(nums)

            low, high = min_max([7, 2, 9, 4])
            print(high - low)
            ''',
            "The function returns the tuple `(2, 9)`, which is unpacked into `low` and `high`. `9 - 2` is 7.",
        ),
        out(
            "What does this print?",
            '''
            record = ("Kabir", [70, 80])
            record[1].append(90)
            print(record)
            ''',
            "The tuple itself can't change, but the list inside it is still mutable, so `append` adds 90 to it.",
        ),
        fill(
            "Fill in the blank so the values are unpacked into three variables.",
            '''
            dob = (2, 10, 1869)
            ____ = dob
            print(day, month, year)
            ''',
            "day, month, year",
            "Listing three names on the left unpacks the three items of the tuple, one into each variable.",
        ),
        fill(
            "Fill in the tuple method that finds the position of `\"Dosa\"`.",
            '''
            menu = ("Idli", "Dosa", "Vada")
            print(menu.____("Dosa"))
            ''',
            "index",
            "`index(x)` returns the position of the first occurrence of x, here 1.",
        ),
        fill(
            "Fill in the built-in that converts the list to a tuple.",
            '''
            scores = [55, 70, 85]
            frozen = ____(scores)
            print(frozen)
            ''',
            "tuple",
            "`tuple(iterable)` builds a new tuple containing the same items, in the same order.",
        ),
    ],
    [
        iv(
            "basic",
            "When would you choose a tuple instead of a list?",
            """
            Choose a tuple when the data is a **fixed record** that shouldn't change:

            - coordinates, dates, RGB colours, `(name, roll)` pairs
            - returning several values from a function
            - **dictionary keys** or set members (lists aren't hashable)
            - constants you want to protect from accidental changes

            Tuples also use slightly less memory and are a little faster to create. If you'll add, remove or reorder items, use a list.

            💡 Interview tip: describe it as "tuple = record, list = collection"; it's a memorable way to put it.
            """,
        ),
        iv(
            "basic",
            "How do you create a tuple with a single element?",
            """
            Add a **trailing comma**: `t = (5,)` or simply `t = 5,`. The parentheses alone don't make a tuple; `(5)` is just the integer 5 in brackets, because parentheses are also used for grouping in maths.

            ```python
            type((5))    # <class 'int'>
            type((5,))   # <class 'tuple'>
            ```

            The empty tuple is `()`.

            💡 Interview tip: say "the comma makes the tuple, not the brackets"; it's the precise rule.
            """,
        ),
        iv(
            "basic",
            "What is tuple packing and unpacking?",
            """
            **Packing** groups values into a tuple: `info = "Asha", 21`. **Unpacking** assigns a tuple's items to variables: `name, age = info`. The counts must match, or Python raises `ValueError`.

            ```python
            a, b = b, a            # swap via packing + unpacking
            first, *rest = 1, 2, 3 # rest = [2, 3]
            ```

            Unpacking works with any iterable (lists, strings) and inside `for` loops.

            💡 Interview tip: the one-line swap is the classic example; mention it early.
            """,
        ),
        iv(
            "basic",
            "Which methods do tuples have?",
            """
            Only two, because tuples can't change:

            - `count(x)`: number of times x appears
            - `index(x[, start[, end]])`: position of the first x (ValueError if missing)

            All the general sequence operations still work: indexing, slicing, `len`, `in`, `min`, `max`, `sum`, `sorted()` (which returns a list), `+` and `*`.

            💡 Interview tip: contrast this with the list's 11 methods; it highlights immutability nicely.
            """,
        ),
        iv(
            "intermediate",
            "Is a tuple truly immutable if it contains a list?",
            """
            The tuple itself is immutable: it always holds the **same objects** in the same order. But if one of those objects is mutable, such as a list, that object can still change:

            ```python
            t = (1, [2, 3])
            t[1].append(4)   # allowed: (1, [2, 3, 4])
            t[1] = [9]       # TypeError
            ```

            Such a tuple is also **not hashable**, so it can't be a dictionary key.

            💡 Interview tip: explain that the tuple stores *references*; the referenced list can change, the references can't.
            """,
        ),
        iv(
            "intermediate",
            "How does a function return multiple values in Python?",
            """
            It returns **one tuple** containing all the values, and the caller usually unpacks it:

            ```python
            def stats(nums):
                return min(nums), max(nums)

            lo, hi = stats([4, 9, 1])
            ```

            For many values or clearer code, return a `namedtuple`, a `dataclass` or a dictionary, so each value has a name instead of a position.

            💡 Interview tip: suggesting a `namedtuple` or `dataclass` for more than three values shows good design sense.
            """,
        ),
        iv(
            "intermediate",
            "What is a namedtuple?",
            """
            `collections.namedtuple` creates a tuple subclass whose fields have **names** as well as positions:

            ```python
            from collections import namedtuple
            Student = namedtuple("Student", ["name", "roll", "marks"])
            s = Student("Asha", 101, 88.5)
            s.name    # 'Asha'
            s[2]      # 88.5
            ```

            It stays immutable and lightweight but reads like an object. `typing.NamedTuple` offers the same with type hints.

            💡 Interview tip: mention `_replace()` for making a modified copy; it shows hands-on use.
            """,
        ),
        iv(
            "intermediate",
            "Are tuples faster than lists?",
            """
            Slightly, in some operations:

            - **Creating** a tuple of constants is faster, because Python can build it once at compile time.
            - Tuples use **less memory**: there is no spare capacity for growth.
            - Iterating and indexing are about the same speed.

            ```python
            import sys
            sys.getsizeof((1, 2, 3)) < sys.getsizeof([1, 2, 3])   # True
            ```

            The bigger reasons to choose a tuple are meaning and safety, not speed.

            💡 Interview tip: say the performance gain is small and the real benefit is immutability; it's a balanced answer.
            """,
        ),
        iv(
            "advanced",
            "How is a tuple's hash computed, and why does that matter?",
            """
            A tuple's hash combines the hashes of all its items, so a tuple is hashable **only if every item is hashable**. Equal tuples always produce equal hashes, which is what dictionaries and sets rely on:

            ```python
            hash((1, "a")) == hash((1, "a"))   # True
            hash((1, [2]))                     # TypeError: unhashable type: 'list'
            ```

            This is why tuples make good **composite keys**, for example `{(row, col): value}` for a grid, or `(city, date)` for caching results.

            💡 Interview tip: the composite-key use case for grids or caches is a strong practical example.
            """,
        ),
        iv(
            "advanced",
            "What does `a, *b, c = range(5)` give, and how does extended unpacking work?",
            """
            Extended unpacking (PEP 3132) lets one starred name collect "everything else":

            ```python
            a, *b, c = range(5)
            # a = 0, b = [1, 2, 3], c = 4
            ```

            Python fills the fixed names from both ends, and the starred name gets the remaining middle items as a **list** (possibly empty). Only one starred name is allowed per assignment. The same `*` syntax spreads values into calls and literals: `print(*items)`, `[*a, *b]`.

            💡 Interview tip: pointing out that `b` is always a list, even from a tuple or range, shows precise knowledge.
            """,
        ),
    ],
    [
        prob(
            "tuple-swap-pair",
            "Swap a pair",
            "easy",
            """
            Write `swap_pair(pair)` that takes a tuple of two items and returns a new tuple with them swapped.

            **Example:** `swap_pair(("Asha", 21))` returns `(21, "Asha")`.
            """,
            "swap_pair",
            '''
            def swap_pair(pair):
                """Return a new tuple with the two items swapped."""
                return pair
            ''',
            [
                ("((\"Asha\", 21),)", "(21, 'Asha')"),
                ("((1, 2),)", "(2, 1)"),
                ("((0, 0),)", "(0, 0)"),
                ("((None, 'x'),)", "('x', None)"),
                ("(((1, 2), [3]),)", "([3], (1, 2))"),
            ],
            [
                "Unpack the pair into two variables: `a, b = pair`.",
                "Return them in the opposite order: `return b, a`.",
            ],
            '''
            def swap_pair(pair):
                """Return a new tuple with the two items swapped."""
                first, second = pair     # unpack
                return second, first     # pack in reverse order
            ''',
        ),
        prob(
            "tuple-min-max-avg",
            "Min, max and average",
            "medium",
            """
            Write `stats(nums)` that returns a tuple `(minimum, maximum, average)` for a list of numbers, with the average **rounded to 2 decimals**. For an empty list return `(None, None, None)`.

            **Example:** `stats([4, 8, 6])` returns `(4, 8, 6.0)`.
            """,
            "stats",
            '''
            def stats(nums):
                """Return (min, max, average rounded to 2 places)."""
                return (0, 0, 0)
            ''',
            [
                ("([4, 8, 6],)", "(4, 8, 6.0)"),
                ("([10, 3, 7, 1],)", "(1, 10, 5.25)"),
                ("([],)", "(None, None, None)"),
                ("([-5, 5],)", "(-5, 5, 0.0)"),
                ("([1, 2, 2],)", "(1, 2, 1.67)"),
            ],
            [
                "Handle the empty list first, before calling `min()` or `max()`.",
                "Return three values separated by commas; Python packs them into a tuple.",
            ],
            '''
            def stats(nums):
                """Return (min, max, average rounded to 2 places)."""
                if not nums:
                    return (None, None, None)
                average = round(sum(nums) / len(nums), 2)
                return min(nums), max(nums), average   # packed into a tuple
            ''',
        ),
        prob(
            "tuple-sort-records",
            "Rank student records",
            "hard",
            """
            Write `rank(records)` that takes a list of `(name, marks)` tuples and returns a list of `(position, name, marks)` tuples, sorted by **marks from highest to lowest**. Students with equal marks are ordered **alphabetically by name** and share the same position (the next position is skipped, like 1, 2, 2, 4).

            **Example:** `rank([("Ravi", 80), ("Asha", 92), ("Kabir", 80)])` returns `[(1, "Asha", 92), (2, "Kabir", 80), (2, "Ravi", 80)]`.
            """,
            "rank",
            '''
            def rank(records):
                """Return (position, name, marks) tuples, best first."""
                return []
            ''',
            [
                ("([('Ravi', 80), ('Asha', 92), ('Kabir', 80)],)", "[(1, 'Asha', 92), (2, 'Kabir', 80), (2, 'Ravi', 80)]"),
                ("([('Zoya', 70)],)", "[(1, 'Zoya', 70)]"),
                ("([],)", "[]"),
                ("([('B', 50), ('A', 50), ('C', 40)],)", "[(1, 'A', 50), (1, 'B', 50), (3, 'C', 40)]"),
                ("([('P', 60), ('Q', 75), ('R', 75), ('S', 60), ('T', 90)],)", "[(1, 'T', 90), (2, 'Q', 75), (2, 'R', 75), (4, 'P', 60), (4, 'S', 60)]"),
            ],
            [
                "Sort with `key=lambda r: (-r[1], r[0])`: negative marks puts the highest first, and the name breaks ties.",
                "While looping with `enumerate(..., start=1)`, reuse the previous position when marks equal the previous student's marks.",
            ],
            '''
            def rank(records):
                """Return (position, name, marks) tuples, best first."""
                ordered = sorted(records, key=lambda r: (-r[1], r[0]))  # marks desc, name asc
                result = []
                for i, (name, marks) in enumerate(ordered, start=1):
                    if result and marks == result[-1][2]:
                        position = result[-1][0]       # tie: same position as before
                    else:
                        position = i                   # skip positions after a tie
                    result.append((position, name, marks))
                return result
            ''',
        ),
    ],
    [
        "Got a TypeError changing a tuple? Ask me for two ways to build an updated copy.",
        "Unpacking error 'too many values'? Show me the line and I'll help you count both sides.",
        "Ask me when a tuple is a better choice than a list for your data.",
        "Want to return several values from a function? I'll hint at how tuples make it easy.",
    ],
)
