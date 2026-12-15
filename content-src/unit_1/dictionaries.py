"""Unit I, topic 9: Dictionaries."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        A **dictionary** (`dict`) stores data as **key: value** pairs, like a real dictionary maps a word to its meaning, or a phone book maps a name to a number. Instead of remembering positions, you look values up by a meaningful key: `prices["samosa"]`. Dictionaries power configuration, JSON data, counters and caches in nearly every Python program.
        """,
        [
            sec(
                "Creating dictionaries and accessing values",
                """
                Write a dictionary with **curly braces**, a colon between each key and value, and commas between pairs:

                `student = {"name": "Asha", "roll": 101, "marks": 88}`

                - Keys must be **unique** and **hashable** (strings, numbers or tuples). Values can be anything, including lists and other dictionaries.
                - Read a value with square brackets: `student["name"]`. A missing key raises a `KeyError`.
                - `.get(key)` returns `None` instead of crashing, and `.get(key, default)` returns your default: `student.get("phone", "not given")`.

                `{}` is an empty dictionary, and `dict(name="Asha", roll=101)` is another way to build one. Since Python 3.7, dictionaries remember the **order** in which keys were inserted.
                """,
                """
                prices = {"samosa": 15, "chai": 10, "vada pav": 20}
                prices["chai"]              # 10
                prices.get("dosa")          # None
                prices.get("dosa", 0)       # 0
                # prices["dosa"]            -> KeyError
                """,
            ),
            sec(
                "Adding, updating and deleting",
                """
                Dictionaries are **mutable**:

                - **Add or update** with assignment: `prices["dosa"] = 40` adds the key if it's new, or replaces the value if it exists.
                - **Merge** another dictionary with `prices.update({"idli": 30, "chai": 12})`, or with the `|` operator (Python 3.9+), which returns a new dictionary.
                - **Delete** with `del prices["chai"]` (KeyError if missing) or `prices.pop("chai")`, which also **returns** the removed value. `pop(key, default)` avoids the error.
                - `setdefault(key, value)` inserts the key only if it's missing, then returns its value.
                - `clear()` empties the dictionary.

                Never add or remove keys **while looping** over a dictionary; Python raises `RuntimeError: dictionary changed size during iteration`. Loop over `list(d)` instead.
                """,
                """
                menu = {"idli": 30}
                menu["dosa"] = 40            # add
                menu["idli"] = 35            # update
                menu.update({"vada": 25})
                price = menu.pop("dosa")     # 40, and removed
                del menu["vada"]
                """,
            ),
            sec(
                "keys(), values(), items() and looping",
                """
                Three methods give **views** of a dictionary:

                - `d.keys()`: all the keys
                - `d.values()`: all the values
                - `d.items()`: `(key, value)` pairs

                Looping over a dictionary directly gives its **keys**. The most useful pattern unpacks each pair:

                `for item, price in menu.items():`

                Views update automatically when the dictionary changes, and you can convert them with `list()`. Built-ins work on them too: `sum(menu.values())` totals the prices and `max(menu, key=menu.get)` finds the key with the biggest value.

                The `in` operator checks **keys**, not values: `"idli" in menu`. To search values, use `30 in menu.values()`. Key lookup is very fast (O(1) on average), even for millions of keys.
                """,
                """
                menu = {"idli": 30, "dosa": 40, "vada": 25}
                for item, price in menu.items():
                    print(item, price)
                sum(menu.values())        # 95
                "idli" in menu            # True (checks keys)
                max(menu, key=menu.get)   # 'dosa'
                """,
            ),
            sec(
                "Dictionary comprehensions and nested dictionaries",
                """
                A **dict comprehension** builds a dictionary in one line:

                `{key_expr: value_expr for item in iterable if condition}`

                For example `{n: n * n for n in range(1, 6)}` maps numbers to their squares, and `{name: m for name, m in marks.items() if m >= 35}` keeps only passing students. To swap keys and values, write `{v: k for k, v in d.items()}`.

                Values can themselves be dictionaries, which models real records:

                `students = {"101": {"name": "Asha", "marks": {"maths": 92}}}`

                Read deep values by chaining keys, as in `students["101"]["marks"]["maths"]`. This shape is exactly how **JSON** data from websites and APIs looks once Python loads it.
                """,
                """
                squares = {n: n * n for n in range(1, 4)}   # {1: 1, 2: 4, 3: 9}
                students = {
                    "101": {"name": "Asha", "city": "Pune"},
                    "102": {"name": "Ravi", "city": "Delhi"},
                }
                students["102"]["city"]                     # 'Delhi'
                """,
            ),
            sec(
                "Counting with a dictionary",
                """
                One of the most common jobs for a dictionary is **counting**: how many times each word appears in a sentence, how many students got each grade, or how many orders came from each city.

                The pattern is: loop over the items, and for each one add 1 to its count, starting from 0 if it's new:

                `counts[word] = counts.get(word, 0) + 1`

                `.get(word, 0)` returns the current count, or 0 the first time a word is seen, so there's no `KeyError`. Once you're comfortable with this, the standard library offers shortcuts: `collections.Counter(words)` does the whole job in one call and has a handy `.most_common(n)` method, and `collections.defaultdict(int)` creates missing counts automatically.
                """,
                """
                words = "chai or coffee or chai".split()
                counts = {}
                for w in words:
                    counts[w] = counts.get(w, 0) + 1
                # {'chai': 2, 'or': 2, 'coffee': 1}
                """,
            ),
        ],
        [
            "A dictionary maps unique, hashable keys to values: `{\"chai\": 10}`.",
            "`d[key]` raises `KeyError` for a missing key; `d.get(key, default)` doesn't.",
            "Assigning `d[key] = value` adds a new key or updates an existing one.",
            "`pop(key)` removes a key and returns its value; `del d[key]` just removes it.",
            "Loop with `for key, value in d.items():`; `in` checks keys.",
            "Dict comprehensions `{k: v for ...}` build dictionaries concisely.",
            "Dictionaries keep insertion order (Python 3.7+) and look up keys in O(1) on average.",
            "`counts[x] = counts.get(x, 0) + 1` is the classic counting pattern.",
        ],
        [
            "Reading a missing key with `d[key]` and getting a `KeyError`; use `.get()` when the key may be absent.",
            "Using a list as a key; keys must be hashable, so use a tuple instead.",
            "Expecting `in` to search values; it checks keys only.",
            "Adding or deleting keys while looping over the dictionary, which raises `RuntimeError`.",
            "Assuming a repeated key keeps both values; the later value overwrites the earlier one.",
        ],
    ),
    [
        ex(
            "Canteen menu: create, read and get",
            '''
            menu = {"samosa": 15, "chai": 10, "vada pav": 20}

            print("Menu:", menu)
            print("Price of chai:", menu["chai"])
            print("Price of dosa:", menu.get("dosa"))
            print("Price of dosa (default):", menu.get("dosa", "not available"))
            print("Number of items:", len(menu))
            print("Is samosa on the menu?", "samosa" in menu)
            print("Is 20 a key?", 20 in menu, "| Is 20 a value?", 20 in menu.values())
            ''',
            """
            Square brackets read the value for a key. `get()` is the safe version: it returns `None` (or your default) for a missing key instead of raising a `KeyError`. `len()` counts the pairs, and `in` checks **keys**, which is why `20 in menu` is False until we look in `menu.values()`.
            """,
        ),
        ex(
            "Updating a student record",
            '''
            student = {"name": "Ravi", "roll": 104, "city": "Nagpur"}

            student["marks"] = 81              # add a new key
            student["city"] = "Pune"           # update an existing key
            student.update({"course": "BCA", "marks": 86})
            print("Updated:", student)

            old_roll = student.pop("roll")
            print("Removed roll:", old_roll)
            del student["course"]
            print("Final:", student)
            print("Phone:", student.setdefault("phone", "not given"))
            print("Keys now:", list(student.keys()))
            ''',
            """
            Assigning to a new key adds it, and assigning to an existing key replaces the value. `update()` does several at once (note that `marks` is overwritten to 86). `pop()` removes a key and hands back its value, while `del` just removes it. `setdefault()` adds `phone` only because it was missing.
            """,
        ),
        ex(
            "Looping with items() and a dict comprehension",
            '''
            marks = {"Asha": 92, "Ravi": 34, "Meena": 78, "Kabir": 29, "Zoya": 85}

            for name, m in marks.items():
                status = "Pass" if m >= 35 else "Fail"
                print(f"{name:<6} {m:>3}  {status}")

            passed = {name: m for name, m in marks.items() if m >= 35}
            print("Passed:", passed)
            print("Class average:", sum(marks.values()) / len(marks))
            print("Topper:", max(marks, key=marks.get))
            print("Sorted by marks:", sorted(marks, key=marks.get, reverse=True))
            ''',
            """
            `items()` gives each `(name, mark)` pair, which we unpack in the `for` line. The dict comprehension keeps only students with 35 or more. `sum(marks.values())` adds all the marks. `max(marks, key=marks.get)` compares the keys by their values, so it returns the topper's name; `sorted` with the same key ranks everyone.
            """,
        ),
        ex(
            "Word frequency counter",
            '''
            text = "the cat sat on the mat and the cat slept"

            counts = {}
            for word in text.split():
                counts[word] = counts.get(word, 0) + 1

            print("Counts:", counts)
            print("Unique words:", len(counts))
            most = max(counts, key=counts.get)
            print(f"Most common: '{most}' ({counts[most]} times)")

            from collections import Counter
            print("Top 2 with Counter:", Counter(text.split()).most_common(2))
            ''',
            """
            For each word, `counts.get(word, 0)` returns its count so far (0 the first time), and we store that plus one. The dictionary keeps words in the order they first appeared. `max` with `key=counts.get` finds the most frequent word. `Counter` from the standard library does the same counting in one line.
            """,
        ),
    ],
    [
        mcq(
            "What does `prices.get(\"dosa\", 0)` return if `\"dosa\"` isn't a key?",
            ["0", "None", "KeyError", "\"dosa\""],
            "0",
            "`get()` returns the default you pass (here 0) when the key is missing. Without a default it would return `None`.",
        ),
        mcq(
            "Which of these can **not** be a dictionary key?",
            ["[1, 2]", "(1, 2)", "\"roll\"", "42"],
            "[1, 2]",
            "Keys must be hashable. Lists can change, so they aren't hashable. Tuples, strings and numbers are fine.",
        ),
        mcq(
            "What is `len({\"a\": 1, \"b\": 2, \"a\": 3})`?",
            ["2", "3", "1", "Error"],
            "2",
            "Keys are unique. The second `\"a\"` overwrites the first, so the dictionary is `{'a': 3, 'b': 2}` with 2 keys.",
        ),
        mcq(
            "Looping `for x in d:` over a dictionary gives you...",
            ["the keys", "the values", "(key, value) pairs", "the indices"],
            "the keys",
            "Iterating over a dictionary yields its keys. Use `.values()` for values and `.items()` for pairs.",
        ),
        out(
            "What is printed?",
            '''
            stock = {"pens": 10, "books": 4}
            stock["pens"] -= 3
            stock["bags"] = 2
            print(stock)
            ''',
            "`pens` drops from 10 to 7, and assigning a new key adds `bags` at the end, because dictionaries keep insertion order.",
        ),
        out(
            "What is the output?",
            '''
            scores = {"A": 5, "B": 9, "C": 7}
            total = 0
            for k, v in scores.items():
                if v > 6:
                    total += v
            print(total)
            ''',
            "Only B (9) and C (7) are greater than 6, so the total is 16.",
        ),
        out(
            "What does this print?",
            '''
            colors = {"red": 1, "green": 2}
            flipped = {v: k for k, v in colors.items()}
            print(flipped[2])
            ''',
            "The comprehension swaps keys and values, giving `{1: 'red', 2: 'green'}`, so key 2 maps to `green`.",
        ),
        fill(
            "Fill in the method that returns the value or a default without raising KeyError.",
            '''
            ages = {"Asha": 20}
            print(ages.____("Ravi", 0))
            ''',
            "get",
            "`get(key, default)` safely returns the default when the key isn't present.",
        ),
        fill(
            "Fill in the method that gives (key, value) pairs for the loop.",
            '''
            capitals = {"Maharashtra": "Mumbai", "Karnataka": "Bengaluru"}
            for state, city in capitals.____():
                print(state, city)
            ''',
            "items",
            "`items()` yields `(key, value)` pairs, which the `for` line unpacks into two variables.",
        ),
        fill(
            "Fill in the blank to count each fruit.",
            '''
            counts = {}
            for f in ["apple", "mango", "apple"]:
                counts[f] = counts.get(f, ____) + 1
            print(counts)
            ''',
            "0",
            "Starting from 0 for an unseen key means the first occurrence makes the count 1.",
        ),
    ],
    [
        iv(
            "basic",
            "What is a dictionary and what are its properties?",
            """
            A dictionary stores **key-value pairs**. Its properties:

            - keys are **unique** and must be **hashable** (str, int, tuple, ...)
            - values can be any type
            - **mutable**: you can add, update and delete pairs
            - **ordered** by insertion since Python 3.7
            - lookup, insertion and deletion by key are **O(1) on average**, because it's a hash table

            ```python
            emp = {"id": 7, "name": "Asha"}
            ```

            💡 Interview tip: say "hash table" and "O(1) average lookup"; that's the core of a strong answer.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `d[key]` and `d.get(key)`?",
            """
            Both return the value for an existing key. For a **missing** key:

            - `d[key]` raises a `KeyError`
            - `d.get(key)` returns `None`, or the default you supply: `d.get(key, 0)`

            Use `[]` when the key must exist (a missing key would be a bug you want to see), and `.get()` when absence is normal, such as optional fields or counters.

            💡 Interview tip: mention `setdefault` and `defaultdict` as related tools for "missing key" situations.
            """,
        ),
        iv(
            "basic",
            "How do you iterate over a dictionary?",
            """
            ```python
            for key in d:              # keys
            for value in d.values():   # values
            for key, value in d.items():   # both
            ```

            `items()` is the most common because you usually need both. The loop follows **insertion order**. To loop in sorted order, use `for k in sorted(d):`. Don't add or remove keys during the loop; iterate over `list(d.items())` if you must.

            💡 Interview tip: mention the "dictionary changed size during iteration" error; it shows practical experience.
            """,
        ),
        iv(
            "basic",
            "How do you merge two dictionaries?",
            """
            ```python
            a = {"x": 1, "y": 2}
            b = {"y": 3, "z": 4}

            a.update(b)        # in place
            merged = a | b     # new dict (Python 3.9+)
            merged = {**a, **b}  # new dict (3.5+)
            ```

            In every method, when both dictionaries have the same key, the value from the **right-hand** dictionary wins, so `y` becomes 3.

            💡 Interview tip: knowing the `|` operator (3.9+) signals you keep up with recent Python versions.
            """,
        ),
        iv(
            "intermediate",
            "Why must dictionary keys be hashable?",
            """
            A dictionary is a **hash table**: it computes `hash(key)` to decide where to store the value, then uses `==` to confirm the match. If a key could change after insertion, its hash would change and the value could never be found again. That's why mutable types such as lists, dicts and sets can't be keys, while strings, numbers, frozensets and tuples of hashable items can.

            ```python
            d = {(19.07, 72.87): "Mumbai"}   # tuple key: fine
            ```

            💡 Interview tip: mention that objects equal under `==` must have equal hashes; it's the rule behind `__hash__`.
            """,
        ),
        iv(
            "intermediate",
            "What are `defaultdict` and `Counter`?",
            """
            Both live in `collections`:

            - **`defaultdict(factory)`** creates a missing key automatically by calling the factory: `defaultdict(list)` for grouping, `defaultdict(int)` for counting.
            - **`Counter(iterable)`** counts items in one call and offers `most_common(n)` and arithmetic between counters.

            ```python
            from collections import Counter, defaultdict
            Counter("banana").most_common(1)   # [('a', 3)]
            groups = defaultdict(list)
            groups["A"].append("Asha")
            ```

            💡 Interview tip: write the manual `get(x, 0) + 1` version first, then show `Counter`; interviewers like both.
            """,
        ),
        iv(
            "intermediate",
            "Are dictionaries ordered in Python?",
            """
            Yes, since Python 3.7 the language **guarantees** that dictionaries keep **insertion order** (CPython 3.6 already did it as an implementation detail). Updating an existing key keeps its position; deleting and re-adding moves it to the end.

            Order is about insertion, not sorting. To get sorted output: `dict(sorted(d.items()))`. `collections.OrderedDict` is still useful for its `move_to_end()` method and order-sensitive equality.

            💡 Interview tip: mention both versions (3.6 implementation detail, 3.7 guarantee); precision impresses.
            """,
        ),
        iv(
            "intermediate",
            "How do you sort a dictionary by its values?",
            """
            Dictionaries can't be sorted in place, but `sorted()` with a `key` returns an ordered list, which you can turn back into a dictionary:

            ```python
            marks = {"Asha": 92, "Ravi": 78, "Zoya": 85}
            ranked = dict(sorted(marks.items(), key=lambda kv: kv[1], reverse=True))
            # {'Asha': 92, 'Zoya': 85, 'Ravi': 78}
            ```

            For just the top keys, `sorted(marks, key=marks.get, reverse=True)[:3]` is shorter.

            💡 Interview tip: mention `heapq.nlargest(3, marks, key=marks.get)` for the top few out of many; it's more efficient.
            """,
        ),
        iv(
            "advanced",
            "How does a Python dictionary work internally?",
            """
            CPython's dict is an **open-addressing hash table**. Since Python 3.6 it uses a compact layout: a small **index array** stores positions into a dense **entries array** of `(hash, key, value)`, which saves memory and preserves insertion order.

            Lookup: compute `hash(key)`, probe the index array, then compare the stored hash and key. Collisions are resolved by **probing** other slots. When the table is about two-thirds full, it **resizes** and re-inserts everything, so insertion is amortised O(1). The worst case, with many colliding hashes, is O(n).

            💡 Interview tip: mention the resize threshold and the compact layout; it shows you've read beyond the basics.
            """,
        ),
        iv(
            "advanced",
            "What happens if you mutate an object used as a dictionary key?",
            """
            Built-in mutable types can't be keys at all, but **your own classes** are hashable by default (by identity). If you define `__hash__` based on fields and then change those fields, the object's hash changes and the dictionary can no longer find it, even though it's still inside:

            ```python
            # key stored under the old hash; lookups with the new hash miss it
            ```

            Rules: objects that are equal must have equal hashes, and a key's hash must not change while it's in a dict. Use immutable keys, such as tuples or `@dataclass(frozen=True)` objects.

            💡 Interview tip: suggesting `dataclass(frozen=True)` as the fix is a strong, modern answer.
            """,
        ),
    ],
    [
        prob(
            "dict-invert",
            "Invert a dictionary",
            "easy",
            """
            Write `invert(d)` that returns a new dictionary with keys and values swapped. Assume all values are unique.

            **Example:** `invert({"MH": "Mumbai", "KA": "Bengaluru"})` returns `{"Mumbai": "MH", "Bengaluru": "KA"}`.
            """,
            "invert",
            '''
            def invert(d):
                """Return a new dict with keys and values swapped."""
                return d
            ''',
            [
                ('({"MH": "Mumbai", "KA": "Bengaluru"},)', "{'Mumbai': 'MH', 'Bengaluru': 'KA'}"),
                ("({1: 'one', 2: 'two'},)", "{'one': 1, 'two': 2}"),
                ("({},)", "{}"),
                ("({'a': 1},)", "{1: 'a'}"),
                ("({'x': (1, 2), 'y': (3, 4)},)", "{(1, 2): 'x', (3, 4): 'y'}"),
            ],
            [
                "Loop over `d.items()` to get each key and value.",
                "A dict comprehension does it in one line: `{v: k for k, v in d.items()}`.",
            ],
            '''
            def invert(d):
                """Return a new dict with keys and values swapped."""
                return {value: key for key, value in d.items()}
            ''',
        ),
        prob(
            "dict-word-frequency",
            "Word frequency",
            "medium",
            """
            Write `word_frequency(text)` that returns a dictionary mapping each word to how many times it appears. Treat words case-insensitively (convert to lowercase) and split on whitespace.

            **Example:** `word_frequency("Chai or chai")` returns `{"chai": 2, "or": 1}`.
            """,
            "word_frequency",
            '''
            def word_frequency(text):
                """Return {word: count} for the lowercase words in text."""
                return {}
            ''',
            [
                ('("Chai or chai",)', "{'chai': 2, 'or': 1}"),
                ('("the cat and the hat",)', "{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}"),
                ('("",)', "{}"),
                ('("Go GO go",)', "{'go': 3}"),
                ('("  spaced   out  words ",)', "{'spaced': 1, 'out': 1, 'words': 1}"),
            ],
            [
                "`text.lower().split()` gives a clean list of words (extra spaces are ignored).",
                "Use `counts[w] = counts.get(w, 0) + 1` inside the loop.",
            ],
            '''
            def word_frequency(text):
                """Return {word: count} for the lowercase words in text."""
                counts = {}
                for word in text.lower().split():     # split() ignores extra spaces
                    counts[word] = counts.get(word, 0) + 1
                return counts
            ''',
        ),
        prob(
            "dict-group-by-city",
            "Group students by city",
            "hard",
            """
            Write `group_by_city(students)` that takes a list of `(name, city)` tuples and returns a dictionary mapping each city to a **sorted** list of names. The cities should appear in the order they are first seen.

            **Example:** `group_by_city([("Ravi", "Pune"), ("Asha", "Delhi"), ("Kabir", "Pune")])` returns `{"Pune": ["Kabir", "Ravi"], "Delhi": ["Asha"]}`.
            """,
            "group_by_city",
            '''
            def group_by_city(students):
                """Return {city: sorted list of names}."""
                return {}
            ''',
            [
                ("([('Ravi', 'Pune'), ('Asha', 'Delhi'), ('Kabir', 'Pune')],)", "{'Pune': ['Kabir', 'Ravi'], 'Delhi': ['Asha']}"),
                ("([('Zoya', 'Goa')],)", "{'Goa': ['Zoya']}"),
                ("([],)", "{}"),
                ("([('B', 'X'), ('A', 'X'), ('C', 'X')],)", "{'X': ['A', 'B', 'C']}"),
                ("([('Meena', 'Chennai'), ('Arjun', 'Kochi'), ('Lata', 'Chennai'), ('Dev', 'Kochi')],)", "{'Chennai': ['Lata', 'Meena'], 'Kochi': ['Arjun', 'Dev']}"),
            ],
            [
                "Use `groups.setdefault(city, []).append(name)` to create the list the first time a city appears.",
                "After the loop, sort each list: `for city in groups: groups[city].sort()`.",
            ],
            '''
            def group_by_city(students):
                """Return {city: sorted list of names}."""
                groups = {}
                for name, city in students:
                    groups.setdefault(city, []).append(name)   # new list on first sight
                for city in groups:
                    groups[city].sort()                        # alphabetical names
                return groups
            ''',
        ),
    ],
    [
        "Got a KeyError? Ask me whether `get()` or a check with `in` fits your case.",
        "Counting things? I can hint at the `get(x, 0) + 1` pattern without writing it all for you.",
        "Ask me how to loop over keys, values or both at once.",
        "Working with nested dictionaries? Paste the data and I'll help you reach the value step by step.",
    ],
)
