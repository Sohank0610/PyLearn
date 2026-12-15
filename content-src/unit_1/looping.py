"""Unit I, topic 4: Looping (reference topic from phase 3)."""

TOPIC = {
    "unit": 1,
    "theory": {
        "intro": "A **loop** repeats a block of code so you don't have to copy it. Python has two loops: `for` walks over the items of a sequence (a list, a string, a `range`), and `while` keeps going as long as a condition stays `True`. Almost every real program, from adding marks to reading a file line by line, uses a loop.",
        "sections": [
            {
                "heading": "The for loop",
                "body": "A `for` loop takes **one item at a time** from an *iterable* and runs the indented body once per item. The loop variable (`mark` below) holds the current item.\n\n- Works with lists, tuples, strings, dictionaries, `range()` and files.\n- The body is the indented block under the `for` line. Python uses **4 spaces** by convention.\n- When the items run out, the loop ends and Python continues with the next unindented line.\n\nUse `for` when you know *what* you are walking over.",
                "code": "for item in iterable:\n    # body: runs once per item\n    statement",
                "diagram": "flowchart TD\n    A[Start] --> B{More items?}\n    B -- Yes --> C[item = next item]\n    C --> D[Run the body]\n    D --> B\n    B -- No --> E[Continue after the loop]"
            },
            {
                "heading": "Counting with range()",
                "body": "`range()` produces a sequence of whole numbers **without building a list**, so it is fast even for millions of numbers.\n\n| Call | Numbers produced |\n|---|---|\n| `range(5)` | 0, 1, 2, 3, 4 |\n| `range(2, 6)` | 2, 3, 4, 5 |\n| `range(1, 10, 3)` | 1, 4, 7 |\n| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |\n\nThe **stop value is never included**. Need 1 to 10? Write `range(1, 11)`. A negative step counts down, but then `start` must be bigger than `stop`, otherwise the range is empty and the loop body never runs. You can also check a range without looping: `len(range(0, 100, 5))` is 20, and `7 in range(1, 10)` is `True`.",
                "code": "range(stop)              # 0 .. stop-1\nrange(start, stop)       # start .. stop-1\nrange(start, stop, step) # jump by step (can be negative)"
            },
            {
                "heading": "The while loop",
                "body": "A `while` loop checks a **condition before every round**. If it is `True`, the body runs; if `False`, the loop stops.\n\nSomething inside the body must eventually make the condition `False` (usually by changing a counter). If nothing changes, you get an **infinite loop**, and PyLearn stops it after 8 seconds.\n\nUse `while` when you don't know in advance how many rounds you need: reading input until the user types `quit`, retrying until an answer is right, or halving a number until it reaches 1.",
                "code": "while condition:\n    # body: runs while condition is True\n    update_something   # so the loop can end",
                "diagram": "flowchart TD\n    A[Start] --> B{condition True?}\n    B -- Yes --> C[Run the body]\n    C --> D[Update the variable]\n    D --> B\n    B -- No --> E[Continue after the loop]"
            },
            {
                "heading": "Nested loops",
                "body": "A loop inside another loop is a **nested loop**. For every single round of the outer loop, the inner loop runs **completely**.\n\n- An outer loop of 3 rounds with an inner loop of 4 rounds runs the inner body 3 × 4 = **12 times**.\n- Typical uses: tables (rows × columns), patterns of stars, comparing every pair of items, and grids in games.\n- Keep nesting shallow. Three or more levels is usually a sign that a function or a better data structure would help.",
                "code": "for row in range(rows):\n    for col in range(cols):\n        # runs rows * cols times\n        statement"
            }
        ],
        "keyPoints": [
            "`for` walks over the items of an iterable; `while` repeats while a condition is True.",
            "`range(start, stop, step)` never includes `stop`.",
            "The loop body is defined by indentation, not by brackets.",
            "Every `while` loop needs something in its body that eventually makes the condition False.",
            "In nested loops the inner loop finishes all of its rounds for each round of the outer loop.",
            "Prefer `for` with `range()` when you know the count; prefer `while` when you wait for an event."
        ],
        "commonMistakes": [
            "Expecting `range(1, 10)` to include 10. It stops at 9.",
            "Forgetting to update the counter in a `while` loop, which makes it run forever.",
            "Mixing tabs and spaces, or forgetting to indent the body, which raises an `IndentationError`.",
            "Changing a list while looping over it with `for`, which skips items. Loop over a copy instead: `for x in items[:]`.",
            "Putting a `print` at the wrong indentation, so it runs once after the loop instead of every round (or the other way round)."
        ]
    },
    "examples": [
        {
            "title": "Sum of marks",
            "code": "marks = [78, 92, 65, 88, 71]\ntotal = 0\n\nfor mark in marks:\n    total = total + mark\n    print(\"Added\", mark, \"-> total so far:\", total)\n\naverage = total / len(marks)\nprint(\"Total:\", total)\nprint(\"Average:\", round(average, 2))",
            "explain": "The `for` loop picks each mark from the list in order. `total` starts at 0 and grows by one mark every round, so after the loop it holds the sum. `len(marks)` counts the items, and dividing gives the average. The two final `print` lines are not indented, so they run once, after the loop finishes.",
            "runnable": True
        },
        {
            "title": "Multiplication table with range()",
            "code": "n = 7\nprint(f\"Table of {n}\")\ntotal = 0\nfor i in range(1, 11):\n    print(f\"{n} x {i:>2} = {n * i:>3}\")\n    total += n * i\nprint(\"Sum of the table:\", total)",
            "explain": "`range(1, 11)` gives 1 to 10 (11 is not included). In every round `i` takes the next number, and the f-string prints one line of the table. `:>2` and `:>3` right-align the numbers so the columns line up, and `total` adds up every product as the loop goes.",
            "runnable": True
        },
        {
            "title": "Guess the number (uses input)",
            "code": "secret = 5\nattempts = 0\nguess = 0\n\nwhile guess != secret:\n    guess = int(input(\"Your guess (1-9): \"))\n    attempts += 1\n    if guess < secret:\n        print(\"Too low!\")\n    elif guess > secret:\n        print(\"Too high!\")\n\nprint(f\"Correct! You took {attempts} attempts.\")",
            "explain": "We don't know how many guesses the player needs, so this is a `while` loop. It keeps asking until `guess` equals `secret`. Each `input()` reads the next line from the **Input** box (prefilled with 7, 3 and 5; change them and run again). `attempts += 1` counts the rounds.",
            "runnable": True,
            "stdin": [
                "7",
                "3",
                "5"
            ]
        },
        {
            "title": "Star pyramid with nested loops",
            "code": "rows = 5\nfor i in range(1, rows + 1):\n    spaces = \" \" * (rows - i)\n    stars = \"\"\n    for j in range(i):\n        stars += \"* \"\n    print(spaces + stars.rstrip())",
            "explain": "The outer loop picks the row number `i` (1 to 5). For each row, the inner loop runs `i` times and adds one star, so row 1 has 1 star and row 5 has 5. The leading spaces shrink as `i` grows, which centres the pyramid.",
            "runnable": True
        }
    ],
    "practice": [
        {
            "type": "mcq",
            "q": "How many times does the body of `for i in range(2, 10, 3):` run?",
            "options": [
                "2",
                "3",
                "4",
                "8"
            ],
            "answer": "3",
            "explain": "`range(2, 10, 3)` gives 2, 5 and 8. The next value, 11, is past the stop value 10, so the body runs 3 times."
        },
        {
            "type": "mcq",
            "q": "Which loop is the best fit when you must keep asking the user for a password until it is correct?",
            "options": [
                "for loop over range(3)",
                "while loop",
                "nested for loop",
                "No loop is needed"
            ],
            "answer": "while loop",
            "explain": "You don't know in advance how many attempts the user needs, so a `while` loop that checks the condition each round is the natural choice."
        },
        {
            "type": "mcq",
            "q": "What happens if the condition of a `while` loop never becomes False?",
            "options": [
                "Python raises a SyntaxError",
                "The loop runs once",
                "The loop runs forever (an infinite loop)",
                "Python skips the loop"
            ],
            "answer": "The loop runs forever (an infinite loop)",
            "explain": "Python keeps re-checking the condition. If nothing in the body changes it, the loop never ends. Always update the variable the condition depends on."
        },
        {
            "type": "mcq",
            "q": "An outer loop runs 4 times and its inner loop runs 5 times per outer round. How many times does the inner body run in total?",
            "options": [
                "9",
                "20",
                "5",
                "45"
            ],
            "answer": "20",
            "explain": "The inner loop runs completely for every outer round: 4 × 5 = 20."
        },
        {
            "type": "output",
            "q": "What is the output?",
            "code": "result = []\nfor ch in \"PyL\":\n    result.append(ch * 2)\nprint(result)",
            "explain": "The loop visits P, y and L. `ch * 2` repeats each character, and `append` adds it to the list, so the list holds three two-letter strings."
        },
        {
            "type": "output",
            "q": "What is printed?",
            "code": "total = 0\nfor n in range(1, 5):\n    total += n\nprint(total)",
            "explain": "`range(1, 5)` is 1, 2, 3, 4 and 1 + 2 + 3 + 4 = 10. The print is outside the loop, so it runs once."
        },
        {
            "type": "output",
            "q": "What is the last number printed?",
            "code": "n = 20\nwhile n > 1:\n    n = n // 2\n    print(n)",
            "explain": "n becomes 10, 5, 2 and then 1. Now `n > 1` is False, so the loop stops. The last value printed is 1."
        },
        {
            "type": "fill",
            "q": "Fill in the blank so the loop prints 10, 8, 6, 4, 2.",
            "code": "for i in range(10, 0, ____):\n    print(i)",
            "answer": "-2",
            "explain": "A negative step counts down. Starting at 10 and stepping by -2 gives 10, 8, 6, 4, 2 and stops before 0."
        },
        {
            "type": "fill",
            "q": "Fill in the keyword that starts a loop that repeats while `count` is below 3.",
            "code": "count = 0\n____ count < 3:\n    print(count)\n    count += 1",
            "answer": "while",
            "explain": "`while condition:` repeats the body while the condition is True. `count += 1` makes sure it eventually becomes False."
        },
        {
            "type": "fill",
            "q": "Fill in the blank so the loop visits every item of `fruits`.",
            "code": "fruits = [\"mango\", \"apple\", \"banana\"]\nfor fruit ____ fruits:\n    print(fruit)",
            "answer": "in",
            "explain": "The `for item in iterable:` syntax uses the keyword `in` to name what you loop over."
        }
    ],
    "interview": [
        {
            "level": "basic",
            "q": "What is the difference between a for loop and a while loop in Python?",
            "a": "A **`for` loop** iterates over the items of an iterable (list, string, `range`, file). The number of rounds is decided by the iterable.\n\nA **`while` loop** repeats as long as a condition is `True`. The number of rounds is not fixed in advance.\n\nRule of thumb: use `for` when you know *what* you loop over, and `while` when you loop *until something happens*.\n\n💡 Interview tip: say *when* you'd choose each loop, not just how they differ; interviewers want judgement."
        },
        {
            "level": "basic",
            "q": "What does range(1, 10, 2) return?",
            "a": "A `range` object that yields **1, 3, 5, 7, 9**. It starts at 1, stops *before* 10 and steps by 2. It is lazy: the numbers are produced one at a time instead of being stored in a list. Wrap it in `list()` to see them all: `list(range(1, 10, 2))`.\n\n💡 Interview tip: mention that `range` is lazy and memory-efficient; it shows you know what happens under the hood."
        },
        {
            "level": "basic",
            "q": "What is an infinite loop and how do you avoid it?",
            "a": "An infinite loop never stops because its condition never becomes `False`, for example `while True:` without a `break`, or a `while` loop that forgets to update its counter.\n\nAvoid it by:\n- updating the variable the condition depends on inside the body,\n- using a clear exit with `break` when you intentionally write `while True:`,\n- preferring `for` with `range()` when the count is known.\n\n💡 Interview tip: if asked to write `while True`, always show the `break` condition first."
        },
        {
            "level": "basic",
            "q": "What is a nested loop? Give an example.",
            "a": "A loop inside another loop. The inner loop runs completely for each round of the outer loop.\n\n```python\nfor row in range(1, 4):\n    for col in range(1, 4):\n        print(row * col, end=\" \")\n    print()\n```\nThis prints a 3 × 3 multiplication grid, so the inner `print` runs 9 times.\n\n💡 Interview tip: state the total number of iterations (outer × inner); it leads naturally into time complexity."
        },
        {
            "level": "intermediate",
            "q": "What is the else clause on a loop and when does it run?",
            "a": "A `for` or `while` loop can have an `else` block. It runs **only if the loop finished normally**, without hitting `break`.\n\n```python\nfor n in [3, 5, 7]:\n    if n % 2 == 0:\n        print(\"found an even number\")\n        break\nelse:\n    print(\"no even numbers\")\n```\nIt is handy for search loops: the `else` is the \"not found\" branch.\n\n💡 Interview tip: few freshers know loop `else`; a one-line search example makes the answer memorable."
        },
        {
            "level": "intermediate",
            "q": "How do you get both the index and the value while looping over a list?",
            "a": "Use **`enumerate()`**:\n\n```python\nfor i, name in enumerate([\"Asha\", \"Ravi\"], start=1):\n    print(i, name)\n```\nIt is cleaner and less error-prone than `for i in range(len(names))` followed by `names[i]`, because there is no index arithmetic to get wrong. `enumerate` works with any iterable, including strings, files and generators, where indexing isn't even possible.\n\n💡 Interview tip: calling `range(len(x))` \"un-Pythonic\" and switching to `enumerate()` is an easy win."
        },
        {
            "level": "intermediate",
            "q": "How do you loop over two lists at the same time?",
            "a": "Use **`zip()`**, which pairs items by position and stops at the shorter list:\n\n```python\nnames = [\"Asha\", \"Ravi\"]\nmarks = [91, 84]\nfor name, mark in zip(names, marks):\n    print(name, mark)\n```\nFrom Python 3.10, `zip(a, b, strict=True)` raises an error if the lengths differ.\n\n💡 Interview tip: mention `strict=True` (Python 3.10+) to show you follow newer Python versions."
        },
        {
            "level": "intermediate",
            "q": "Why is it risky to modify a list while iterating over it, and what should you do instead?",
            "a": "The `for` loop tracks a position in the list. Removing items shifts the remaining items left, so the loop **skips** the item after each removal.\n\nSafer options:\n- loop over a copy: `for x in items[:]`\n- build a new list: `items = [x for x in items if x > 0]`\n\n💡 Interview tip: describe the bug (skipped items) before the fix; it proves you have actually hit it."
        },
        {
            "level": "advanced",
            "q": "How does a for loop work internally?",
            "a": "`for x in obj` calls **`iter(obj)`** to get an iterator, then repeatedly calls **`next()`** on it. Each value is assigned to `x` and the body runs. When the iterator raises **`StopIteration`**, the loop ends quietly (and runs the `else` block, if any).\n\nThat is why any object that implements `__iter__` (lists, strings, files, generators, your own classes) works in a `for` loop.\n\n💡 Interview tip: drawing `iter()` → `next()` → `StopIteration` on the whiteboard answers most follow-ups."
        },
        {
            "level": "advanced",
            "q": "How would you speed up a slow loop in Python?",
            "a": "- **Move work out of the loop**: compute constants once, and cache attribute lookups.\n- Use **built-ins written in C**: `sum()`, `max()`, `any()`, `sorted()`, `str.join()`.\n- Use **comprehensions** instead of `append` in a loop.\n- Pick the **right data structure**: `in` on a `set` is O(1) but on a `list` it is O(n).\n- For number crunching, use **NumPy** vectorised operations instead of Python loops.\n- Measure first with `timeit` or `cProfile` so you optimise the real bottleneck.\n\n💡 Interview tip: always say \"I would profile first\"; optimising without measuring is a red flag."
        }
    ],
    "coding": [
        {
            "id": "looping-sum-of-evens",
            "title": "Sum of even numbers",
            "difficulty": "easy",
            "statement": "Write a function `sum_of_evens(n)` that returns the sum of all **even** numbers from 1 to `n` (including `n`).\n\nIf `n` is less than 2, return `0`.\n\n**Example:** `sum_of_evens(10)` returns `30`, because 2 + 4 + 6 + 8 + 10 = 30.",
            "functionName": "sum_of_evens",
            "starter": "def sum_of_evens(n):\n    \"\"\"Return the sum of the even numbers from 1 to n (0 if n < 2).\"\"\"\n    total = 0\n    # loop over the numbers and add the even ones\n    return total\n",
            "tests": [
                {
                    "input": "10",
                    "output": "30",
                    "hidden": False
                },
                {
                    "input": "7",
                    "output": "12",
                    "hidden": False
                },
                {
                    "input": "1",
                    "output": "0",
                    "hidden": True
                },
                {
                    "input": "2",
                    "output": "2",
                    "hidden": True
                },
                {
                    "input": "100",
                    "output": "2550",
                    "hidden": True
                }
            ],
            "hints": [
                "Use `range()` to visit every number from 1 to n. Remember the stop value is not included.",
                "A number is even when `number % 2 == 0`."
            ],
            "solution": "def sum_of_evens(n):\n    total = 0\n    for number in range(2, n + 1, 2):\n        total += number\n    return total\n"
        },
        {
            "id": "looping-fizzbuzz",
            "title": "FizzBuzz list",
            "difficulty": "medium",
            "statement": "Write a function `fizzbuzz(n)` that returns a **list of strings** for the numbers 1 to `n`:\n\n- `\"FizzBuzz\"` if the number is divisible by both 3 and 5\n- `\"Fizz\"` if it is divisible by 3\n- `\"Buzz\"` if it is divisible by 5\n- otherwise the number itself as a string\n\n**Example:** `fizzbuzz(5)` returns `[\"1\", \"2\", \"Fizz\", \"4\", \"Buzz\"]`.",
            "functionName": "fizzbuzz",
            "starter": "def fizzbuzz(n):\n    \"\"\"Return the FizzBuzz strings for the numbers 1 to n.\"\"\"\n    result = []\n    # your loop here\n    return result\n",
            "tests": [
                {
                    "input": "5",
                    "output": "['1', '2', 'Fizz', '4', 'Buzz']",
                    "hidden": False
                },
                {
                    "input": "3",
                    "output": "['1', '2', 'Fizz']",
                    "hidden": False
                },
                {
                    "input": "15",
                    "output": "['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']",
                    "hidden": True
                },
                {
                    "input": "1",
                    "output": "['1']",
                    "hidden": True
                },
                {
                    "input": "0",
                    "output": "[]",
                    "hidden": True
                }
            ],
            "hints": [
                "Loop with `for i in range(1, n + 1)` and build the list with `append`.",
                "Check the \"both 3 and 5\" case **first**, otherwise 15 would become just \"Fizz\"."
            ],
            "solution": "def fizzbuzz(n):\n    result = []\n    for i in range(1, n + 1):\n        if i % 15 == 0:\n            result.append(\"FizzBuzz\")\n        elif i % 3 == 0:\n            result.append(\"Fizz\")\n        elif i % 5 == 0:\n            result.append(\"Buzz\")\n        else:\n            result.append(str(i))\n    return result\n"
        },
        {
            "id": "looping-primes-up-to",
            "title": "Primes up to n",
            "difficulty": "hard",
            "statement": "Write a function `primes_up_to(n)` that returns a list of all **prime numbers** from 2 to `n` (including `n`), in increasing order. Use nested loops: the outer loop picks a candidate, the inner loop tries divisors.\n\nA prime has exactly two divisors: 1 and itself. 1 is **not** prime.\n\n**Example:** `primes_up_to(10)` returns `[2, 3, 5, 7]`.\n\nYour function should handle `n` up to 5000 quickly.",
            "functionName": "primes_up_to",
            "starter": "def primes_up_to(n):\n    \"\"\"Return every prime number from 2 to n, in increasing order.\"\"\"\n    primes = []\n    # outer loop: candidates from 2 to n\n    # inner loop: check divisors\n    return primes\n",
            "tests": [
                {
                    "input": "10",
                    "output": "[2, 3, 5, 7]",
                    "hidden": False
                },
                {
                    "input": "20",
                    "output": "[2, 3, 5, 7, 11, 13, 17, 19]",
                    "hidden": False
                },
                {
                    "input": "1",
                    "output": "[]",
                    "hidden": True
                },
                {
                    "input": "2",
                    "output": "[2]",
                    "hidden": True
                },
                {
                    "input": "50",
                    "output": "[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]",
                    "hidden": True
                }
            ],
            "hints": [
                "Start the outer loop at 2: `for candidate in range(2, n + 1)`.",
                "You only need to try divisors up to the square root: `while d * d <= candidate`. Set a flag such as `is_prime = False` when you find a divisor, and `break` early."
            ],
            "solution": "def primes_up_to(n):\n    primes = []\n    for candidate in range(2, n + 1):\n        is_prime = True\n        d = 2\n        while d * d <= candidate:\n            if candidate % d == 0:\n                is_prime = False\n                break\n            d += 1\n        if is_prime:\n            primes.append(candidate)\n    return primes\n"
        }
    ],
    "vedaHints": [
        "Ask me why a while loop never stops: I'll help you find what should change inside it.",
        "Stuck on range()? Ask me to show the numbers a range produces before you loop.",
        "Paste a nested loop and ask me to trace the first two rounds step by step."
    ]
}
