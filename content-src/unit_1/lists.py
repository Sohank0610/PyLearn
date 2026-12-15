"""Unit I, topic 7: Lists."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        A **list** is an ordered, changeable collection: a class register, a shopping cart, a cricket team's scores. It can grow and shrink, hold any type of value and be sorted, searched and sliced. Lists are the workhorse data structure of Python, so you'll use them in almost every program you write.
        """,
        [
            sec(
                "Creating and accessing lists",
                """
                Write a list with **square brackets** and commas: `marks = [78, 92, 65]`. A list can mix types (`["Asha", 21, True]`) and can even contain other lists. `[]` is an empty list, and `list("abc")` builds `['a', 'b', 'c']` from any iterable.

                Lists use the same **indexing** and **slicing** as strings: `marks[0]` is the first item, `marks[-1]` the last, and `marks[1:3]` a new list containing items 1 and 2. `len(marks)` gives the number of items, and `in` checks membership.

                Looping over a list with `for item in marks:` visits every item in order. Use `enumerate(marks)` when you also need the position.
                """,
                """
                marks = [78, 92, 65, 88]
                marks[0]        # 78
                marks[-1]       # 88
                marks[1:3]      # [92, 65]
                len(marks)      # 4
                92 in marks     # True
                """,
            ),
            sec(
                "Lists are mutable",
                """
                Unlike strings, lists can be **changed in place**:

                - replace an item: `marks[0] = 80`
                - replace a slice: `marks[1:3] = [90, 70]`
                - delete: `del marks[0]`

                Mutability has an important side effect. Assignment does **not** copy a list; it gives the same list a second name:

                `a = [1, 2]; b = a; b.append(3)` → now `a` is `[1, 2, 3]` too.

                To get an independent copy, use `a.copy()`, `list(a)` or `a[:]`. These make a **shallow copy**: for a list of lists, the inner lists are still shared, so use `copy.deepcopy()` when you need the inner lists copied as well.
                """,
                """
                a = [1, 2, 3]
                b = a           # same list, two names
                c = a.copy()    # independent copy
                b.append(4)
                print(a)        # [1, 2, 3, 4]
                print(c)        # [1, 2, 3]
                """,
            ),
            sec(
                "List methods",
                """
                | Method | What it does |
                |---|---|
                | `append(x)` | add one item at the end |
                | `extend(iterable)` | add every item from another list |
                | `insert(i, x)` | insert `x` at position `i` |
                | `remove(x)` | delete the first `x` (ValueError if missing) |
                | `pop(i)` | remove and **return** the item at `i` (last by default) |
                | `index(x)` | position of the first `x` |
                | `count(x)` | how many times `x` appears |
                | `sort()` / `reverse()` | reorder **in place** |
                | `clear()` | remove everything |

                Most of these methods change the list and return `None`, so `marks = marks.sort()` throws your list away. Write `marks.sort()` on its own line. Built-ins also work on lists: `sum()`, `min()`, `max()` and `len()`.
                """,
                """
                cart = ["rice", "dal"]
                cart.append("ghee")          # ['rice', 'dal', 'ghee']
                cart.insert(0, "atta")       # ['atta', 'rice', 'dal', 'ghee']
                cart.extend(["salt", "oil"])
                last = cart.pop()            # 'oil'
                cart.remove("dal")
                """,
            ),
            sec(
                "sorted() vs .sort()",
                """
                Both put items in order, but they differ in an important way:

                - `marks.sort()` sorts the list **in place** and returns `None`. The original order is lost.
                - `sorted(marks)` returns a **new sorted list** and leaves the original untouched. It works on any iterable, including tuples, strings and dictionary keys.

                Both accept `reverse=True` for descending order and `key=` for custom ordering: `sorted(names, key=len)` sorts by length, and `sorted(words, key=str.lower)` sorts alphabetically while ignoring case. Python's sort is **stable**: items that compare equal keep their original relative order, which lets you sort by several criteria one after another.
                """,
                """
                scores = [45, 12, 88, 67]
                ranked = sorted(scores, reverse=True)  # new list [88, 67, 45, 12]
                scores.sort()                          # scores is now [12, 45, 67, 88]
                names = ["Ravi", "Asha", "Lakshmi"]
                sorted(names, key=len)                 # ['Ravi', 'Asha', 'Lakshmi']
                """,
            ),
            sec(
                "List comprehensions and nested lists",
                """
                A **list comprehension** builds a new list in one readable line:

                `[expression for item in iterable if condition]`

                `[m + 5 for m in marks]` adds 5 grace marks to everyone, and `[m for m in marks if m >= 35]` keeps only passing marks. It replaces the four-line "create an empty list, loop, check, append" pattern, and it's usually faster.

                A **nested list** is a list of lists, perfect for tables: `grid = [[1, 2, 3], [4, 5, 6]]`. Access one cell with two indices, `grid[1][2]` (row 1, column 2 → `6`). Loop through it with two nested `for` loops, or flatten it with `[x for row in grid for x in row]`.
                """,
                """
                marks = [32, 78, 45, 91]
                passed = [m for m in marks if m >= 35]   # [78, 45, 91]
                squares = [n * n for n in range(1, 6)]   # [1, 4, 9, 16, 25]
                grid = [[1, 2, 3], [4, 5, 6]]
                grid[1][2]                               # 6
                """,
            ),
        ],
        [
            "Lists are ordered, mutable collections written with `[ ]`.",
            "Indexing and slicing work just like strings; slicing returns a new list.",
            "`append` adds one item, `extend` adds many, `insert` adds at a position.",
            "`pop()` returns the removed item; `remove(x)` deletes by value.",
            "`.sort()` changes the list and returns `None`; `sorted()` returns a new list.",
            "`b = a` shares one list; use `a.copy()` (or `deepcopy` for nested lists) to copy.",
            "List comprehensions `[expr for x in items if cond]` build lists concisely.",
        ],
        [
            "Writing `marks = marks.sort()`, which sets `marks` to `None`.",
            "Expecting `b = a` to copy a list; both names now point to the same list.",
            "Using `append` to add several items and getting a list inside a list; use `extend`.",
            "Removing items from a list while looping over it, which skips items.",
            "Creating a grid with `[[0] * 3] * 3`, which repeats the same inner list three times.",
        ],
    ),
    [
        ex(
            "Class marks: access, slice and summarise",
            '''
            marks = [78, 92, 65, 88, 71, 95]

            print("First:", marks[0], "| Last:", marks[-1])
            print("Top three entries:", marks[:3])
            print("Total:", sum(marks), "| Average:", round(sum(marks) / len(marks), 2))
            print("Highest:", max(marks), "| Lowest:", min(marks))
            print("Did anyone score 92?", 92 in marks)

            for rank, m in enumerate(sorted(marks, reverse=True)[:3], start=1):
                print(f"Rank {rank}: {m}")
            ''',
            """
            Indexing and slicing work exactly as with strings. The built-ins `sum`, `max`, `min` and `len` summarise the list in one call each. `sorted(..., reverse=True)` returns a **new** list from highest to lowest; we slice off the top three and number them with `enumerate`. The original `marks` list is unchanged.
            """,
        ),
        ex(
            "Shopping cart with list methods",
            '''
            cart = ["rice", "dal"]
            cart.append("ghee")
            cart.insert(0, "atta")
            cart.extend(["salt", "sugar"])
            print("Cart:", cart)

            removed = cart.pop()
            print("Removed last item:", removed)
            cart.remove("dal")
            print("After removing dal:", cart)
            print("Position of ghee:", cart.index("ghee"))
            cart.sort()
            print("Sorted cart:", cart)
            print("Items in cart:", len(cart))
            ''',
            """
            `append` adds one item at the end, `insert(0, ...)` puts one at the front and `extend` adds every item of another list. `pop()` removes the last item **and returns it**, while `remove()` deletes by value. `index()` finds a position, and `sort()` reorders the list in place (alphabetically for strings).
            """,
        ),
        ex(
            "Copying lists: the shared-list trap",
            '''
            original = [10, 20, 30]
            alias = original          # same list, second name
            copy_ = original.copy()   # a new, independent list

            alias.append(40)
            print("original:", original)
            print("alias:   ", alias)
            print("copy_:   ", copy_)
            print("alias is original?", alias is original)

            scores = [3, 1, 2]
            result = scores.sort()
            print("sort() returned:", result, "| scores:", scores)
            print("sorted() returned:", sorted([3, 1, 2]))
            ''',
            """
            `alias = original` doesn't copy anything; both names point to one list, so appending through `alias` also changes `original`. `copy()` creates a separate list that keeps the old values. The last part shows why `x = x.sort()` is a bug: `sort()` works in place and returns `None`, while `sorted()` returns a new list.
            """,
        ),
        ex(
            "List comprehensions and a marks table",
            '''
            marks = [32, 78, 45, 91, 28, 66]
            with_grace = [m + 5 for m in marks]
            passed = [m for m in marks if m >= 35]
            print("With 5 grace marks:", with_grace)
            print("Passed:", passed, "->", len(passed), "students")

            table = [
                ["Asha", 88, 92],
                ["Ravi", 75, 81],
                ["Meena", 93, 89],
            ]
            for name, maths, science in table:
                print(f"{name:<6} total = {maths + science}")
            print("Ravi's science mark:", table[1][2])
            ''',
            """
            The first comprehension transforms every item, and the second keeps only the items that pass the `if`. `table` is a nested list: each row is itself a list, so `table[1][2]` means row 1 (Ravi), column 2 (science). Unpacking `name, maths, science` in the `for` line names each column.
            """,
        ),
    ],
    [
        mcq(
            "What is the difference between `append([4, 5])` and `extend([4, 5])` on `nums = [1, 2, 3]`?",
            [
                "append adds one nested list; extend adds 4 and 5 separately",
                "They do exactly the same thing",
                "append adds 4 and 5 separately; extend adds a nested list",
                "extend raises an error with a list",
            ],
            "append adds one nested list; extend adds 4 and 5 separately",
            "`append` adds its argument as a single item, giving `[1, 2, 3, [4, 5]]`. `extend` adds each item, giving `[1, 2, 3, 4, 5]`.",
        ),
        mcq(
            "After `a = [1, 2]` and `b = a` and `b.append(3)`, what is `a`?",
            ["[1, 2, 3]", "[1, 2]", "[3]", "An error"],
            "[1, 2, 3]",
            "`b = a` gives the same list a second name, so changes made through `b` are visible through `a`.",
        ),
        mcq(
            "What does `nums.sort()` return?",
            ["None", "The sorted list", "A new sorted copy", "True"],
            "None",
            "`list.sort()` sorts in place and returns `None`. Use `sorted(nums)` if you need a returned list.",
        ),
        mcq(
            "Which expression gives `[2, 4, 6, 8, 10]`?",
            [
                "[n * 2 for n in range(1, 6)]",
                "[n * 2 for n in range(5)]",
                "[n for n in range(2, 10, 2)]",
                "list(range(2, 10))",
            ],
            "[n * 2 for n in range(1, 6)]",
            "`range(1, 6)` gives 1 to 5, and doubling each gives 2 to 10. `range(5)` would start at 0, and `range(2, 10, 2)` stops before 10.",
        ),
        out(
            "What is printed?",
            '''
            nums = [5, 3, 8]
            nums.insert(1, 7)
            last = nums.pop()
            print(nums, last)
            ''',
            "`insert(1, 7)` gives `[5, 7, 3, 8]`. `pop()` removes and returns the last item, 8, leaving `[5, 7, 3]`.",
        ),
        out(
            "What is the output?",
            '''
            grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
            diagonal = [grid[i][i] for i in range(3)]
            print(diagonal, grid[2][0])
            ''',
            "The comprehension picks `grid[0][0]`, `grid[1][1]` and `grid[2][2]`: 1, 5 and 9. `grid[2][0]` is the first item of the last row, 7.",
        ),
        out(
            "What does this print?",
            '''
            letters = ["d", "a", "c", "b"]
            new = sorted(letters)
            letters.reverse()
            print(new, letters)
            ''',
            "`sorted()` returns a new alphabetical list. `reverse()` flips the original in place, so it becomes `['b', 'c', 'a', 'd']`.",
        ),
        fill(
            "Fill in the method that adds `\"pen\"` to the end of the list.",
            '''
            bag = ["book", "box"]
            bag.____("pen")
            print(bag)
            ''',
            "append",
            "`append(x)` adds a single item to the end of a list, in place.",
        ),
        fill(
            "Fill in the comprehension condition so only even numbers are kept.",
            '''
            nums = [3, 8, 11, 14, 20]
            evens = [n for n in nums if ____]
            print(evens)
            ''',
            "n % 2 == 0",
            "The `if` part of a comprehension filters items; `n % 2 == 0` is true only for even numbers.",
        ),
        fill(
            "Fill in the method that makes an independent copy, so `backup` keeps the old values.",
            '''
            scores = [10, 20]
            backup = scores.____()
            scores.append(30)
            print(backup)
            ''',
            "copy",
            "`copy()` creates a new list with the same items. Appending to `scores` afterwards doesn't affect `backup`.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between a list and a tuple?",
            """
            | List | Tuple |
            |---|---|
            | mutable (can change) | immutable |
            | `[1, 2, 3]` | `(1, 2, 3)` |
            | many methods (`append`, `sort`, ...) | only `count` and `index` |
            | not hashable | hashable if its items are, so usable as a dict key |
            | slightly more memory | lighter and a little faster |

            Use a list for a collection that changes (a cart) and a tuple for a fixed record (coordinates, an RGB colour).

            💡 Interview tip: always mention "tuple can be a dictionary key"; it's the practical difference interviewers look for.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `append()` and `extend()`?",
            """
            `append(x)` adds `x` as **one** item, even if `x` is a list. `extend(iterable)` adds **each element** of the iterable:

            ```python
            a = [1, 2]
            a.append([3, 4])   # [1, 2, [3, 4]]
            b = [1, 2]
            b.extend([3, 4])   # [1, 2, 3, 4]
            ```

            `a += [3, 4]` behaves like `extend`. Both methods change the list in place and return `None`.

            💡 Interview tip: show the nested-list result of `append`; it makes the difference instantly clear.
            """,
        ),
        iv(
            "basic",
            "How do you remove items from a list?",
            """
            - `remove(x)`: deletes the first occurrence of the **value** x (ValueError if missing).
            - `pop(i)`: removes the item at **index** i and returns it; `pop()` takes the last item.
            - `del lst[i]` or `del lst[a:b]`: deletes by index or slice; returns nothing.
            - `clear()`: empties the whole list.
            - To remove **all** matches, build a new list: `[x for x in lst if x != value]`.

            💡 Interview tip: mention that `pop()` from the end is O(1) but `pop(0)` is O(n); use `collections.deque` for queues.
            """,
        ),
        iv(
            "basic",
            "What is a list comprehension?",
            """
            A concise way to create a list from an iterable:

            ```python
            squares = [n * n for n in range(1, 6)]   # [1, 4, 9, 16, 25]
            passed = [m for m in marks if m >= 35]
            ```

            The structure is `[expression for item in iterable if condition]`. It's more readable and usually faster than a loop with `append`. Similar syntax creates sets `{...}`, dictionaries `{k: v ...}` and generators `(...)`.

            💡 Interview tip: add "don't use comprehensions for side effects like printing"; use a normal loop for those.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `sort()` and `sorted()`?",
            """
            - `list.sort()` sorts **in place**, works only on lists and returns `None`.
            - `sorted(iterable)` returns a **new list**, works on any iterable and leaves the original unchanged.

            Both accept `key=` and `reverse=True` and use the same stable algorithm (Timsort, O(n log n)).

            ```python
            students = [("Asha", 88), ("Ravi", 92)]
            sorted(students, key=lambda s: s[1], reverse=True)
            ```

            💡 Interview tip: mention stability; it lets you sort by a secondary key first and then by the primary key.
            """,
        ),
        iv(
            "intermediate",
            "Explain shallow copy vs deep copy for lists.",
            """
            A **shallow copy** (`lst.copy()`, `lst[:]`, `list(lst)`) creates a new outer list, but the inner objects are **shared**. A **deep copy** (`copy.deepcopy(lst)`) recursively copies everything.

            ```python
            import copy
            a = [[1, 2], [3, 4]]
            s = a.copy()
            d = copy.deepcopy(a)
            a[0].append(99)
            # s[0] is [1, 2, 99]   (shared inner list)
            # d[0] is [1, 2]       (independent)
            ```

            For flat lists of numbers or strings, a shallow copy is enough.

            💡 Interview tip: draw the boxes and arrows; visualising shared inner lists convinces interviewers.
            """,
        ),
        iv(
            "intermediate",
            "Why does `[[0] * 3] * 3` create a buggy grid?",
            """
            `[0] * 3` creates one inner list, and `* 3` repeats **references** to that same list three times. Changing one row changes all of them:

            ```python
            grid = [[0] * 3] * 3
            grid[0][0] = 1
            # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
            ```

            Use a comprehension so each row is a new list: `grid = [[0] * 3 for _ in range(3)]`.

            💡 Interview tip: explain that `*` copies references, not objects; that one sentence shows real understanding.
            """,
        ),
        iv(
            "intermediate",
            "How do you remove duplicates from a list while keeping the order?",
            """
            `set(lst)` removes duplicates but loses the order. To keep the first occurrence of each item in order:

            ```python
            items = [3, 1, 3, 2, 1]
            unique = list(dict.fromkeys(items))   # [3, 1, 2]
            ```

            This works because dictionaries keep insertion order (Python 3.7+). A manual alternative uses a `seen` set inside a loop. Both are O(n).

            💡 Interview tip: mention why `dict.fromkeys` works (ordered dicts); it shows you know a modern Python guarantee.
            """,
        ),
        iv(
            "advanced",
            "How are Python lists implemented, and what are the time complexities?",
            """
            A CPython list is a **dynamic array** of pointers to objects. It over-allocates spare capacity, so `append` is **amortised O(1)**.

            | Operation | Cost |
            |---|---|
            | index `lst[i]`, `len`, `append`, `pop()` | O(1) |
            | `insert(0, x)`, `pop(0)`, `remove`, `x in lst` | O(n) |
            | slice of length k | O(k) |
            | `sort` | O(n log n) |

            For frequent adds and removes at the front, use `collections.deque`; for fast membership tests, use a `set`.

            💡 Interview tip: the words "dynamic array" and "amortised O(1) append" are exactly what interviewers listen for.
            """,
        ),
        iv(
            "advanced",
            "Why shouldn't you use a mutable default argument like `def add(item, lst=[]):`?",
            """
            Default values are evaluated **once**, when the function is defined. The same list is reused on every call, so it keeps growing:

            ```python
            def add(item, lst=[]):
                lst.append(item)
                return lst
            add(1)   # [1]
            add(2)   # [1, 2]  surprise!
            ```

            The fix is to use `None` as the default and create a new list inside:

            ```python
            def add(item, lst=None):
                if lst is None:
                    lst = []
                lst.append(item)
                return lst
            ```

            💡 Interview tip: this is one of the most frequently asked Python gotchas; explain *why* (evaluated once at definition time).
            """,
        ),
    ],
    [
        prob(
            "list-second-largest",
            "Second largest number",
            "easy",
            """
            Write `second_largest(nums)` that returns the second largest **distinct** value in the list. If there isn't one (fewer than two distinct values), return `None`.

            **Example:** `second_largest([45, 88, 67, 88, 12])` returns `67`.
            """,
            "second_largest",
            '''
            def second_largest(nums):
                """Return the second largest distinct value, or None."""
                return max(nums)
            ''',
            [
                ("([45, 88, 67, 88, 12],)", "67"),
                ("([5, 5, 5],)", "None"),
                ("([],)", "None"),
                ("([-3, -1, -2],)", "-2"),
                ("([10, 20],)", "10"),
            ],
            [
                "Remove duplicates with `set()`, then sort the result.",
                "If the set has fewer than 2 values, return `None`; otherwise take the second item from the end.",
            ],
            '''
            def second_largest(nums):
                """Return the second largest distinct value, or None."""
                unique = sorted(set(nums))   # distinct values, smallest first
                if len(unique) < 2:
                    return None
                return unique[-2]            # second from the end
            ''',
        ),
        prob(
            "list-chunks",
            "Split into chunks",
            "medium",
            """
            Write `chunks(items, size)` that splits a list into consecutive sub-lists of length `size`. The last chunk may be shorter.

            **Example:** `chunks([1, 2, 3, 4, 5], 2)` returns `[[1, 2], [3, 4], [5]]`.
            """,
            "chunks",
            '''
            def chunks(items, size):
                """Split items into lists of at most `size` elements."""
                return [items]
            ''',
            [
                ("([1, 2, 3, 4, 5], 2)", "[[1, 2], [3, 4], [5]]"),
                ("(['a', 'b', 'c'], 3)", "[['a', 'b', 'c']]"),
                ("([], 4)", "[]"),
                ("([1, 2, 3], 5)", "[[1, 2, 3]]"),
                ("([1, 2, 3, 4, 5, 6, 7], 3)", "[[1, 2, 3], [4, 5, 6], [7]]"),
            ],
            [
                "`range(0, len(items), size)` gives the start index of each chunk.",
                "Slice `items[i:i + size]` for each start index; a comprehension does it in one line.",
            ],
            '''
            def chunks(items, size):
                """Split items into lists of at most `size` elements."""
                # each i is the start of a chunk: 0, size, 2*size, ...
                return [items[i:i + size] for i in range(0, len(items), size)]
            ''',
        ),
        prob(
            "list-rotate",
            "Rotate a list",
            "hard",
            """
            Write `rotate(items, k)` that returns a **new** list rotated to the **right** by `k` positions. `k` may be larger than the length, or negative (rotate left). Don't change the original list.

            **Examples:**
            - `rotate([1, 2, 3, 4, 5], 2)` returns `[4, 5, 1, 2, 3]`
            - `rotate([1, 2, 3, 4, 5], -1)` returns `[2, 3, 4, 5, 1]`
            """,
            "rotate",
            '''
            def rotate(items, k):
                """Return a new list rotated right by k positions."""
                return items
            ''',
            [
                ("([1, 2, 3, 4, 5], 2)", "[4, 5, 1, 2, 3]"),
                ("([1, 2, 3, 4, 5], -1)", "[2, 3, 4, 5, 1]"),
                ("([], 3)", "[]"),
                ("([7, 8, 9], 7)", "[9, 7, 8]"),
                ("(['a', 'b'], 0)", "['a', 'b']"),
            ],
            [
                "Rotating by the list's length gives the same list, so use `k % len(items)` (and handle an empty list first).",
                "A right rotation by k is `items[-k:] + items[:-k]`; be careful when k is 0.",
            ],
            '''
            def rotate(items, k):
                """Return a new list rotated right by k positions."""
                if not items:
                    return []
                k %= len(items)              # handles big and negative k
                if k == 0:
                    return items[:]          # a copy, never the same list
                return items[-k:] + items[:-k]
            ''',
        ),
    ],
    [
        "Did `sort()` give you None? Ask me why, and how `sorted()` differs.",
        "Changed one list and another changed too? Ask me about aliasing and copies.",
        "Want to turn a loop into a list comprehension? Paste it and I'll guide you step by step.",
        "Not sure whether you need append or extend? Tell me what you're adding and I'll hint.",
    ],
)
