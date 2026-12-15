"""Unit I, topic 6: String manipulation."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    1,
    theory(
        """
        A **string** (`str`) is a sequence of characters: a name, a PNR number, a tweet, a whole book. Strings are everywhere in real programs: cleaning user input, building messages and reading files. In this topic you'll learn to pick out characters, slice pieces, use built-in string methods and format text neatly with f-strings.
        """,
        [
            sec(
                "Creating strings and escape characters",
                """
                Write a string inside single quotes `'...'`, double quotes `"..."` or, for several lines, triple quotes `\"\"\"...\"\"\"`. Single and double quotes work the same way; pick the one that lets you include the other inside: `"It's raining"`.

                Some characters need an **escape sequence** that starts with a backslash:

                | Escape | Meaning |
                |---|---|
                | `\\n` | new line |
                | `\\t` | tab |
                | `\\'` `\\"` | a quote inside the same kind of quotes |
                | `\\\\` | a real backslash |

                A **raw string** `r"C:\\new\\data"` treats backslashes literally, which is handy for Windows paths and regular expressions. `len(s)` counts the characters, including spaces.
                """,
                """
                s1 = 'Hello'
                s2 = "It's Python"
                s3 = \"\"\"Line one
                Line two\"\"\"
                path = r"C:\\new\\data"   # raw string
                print("Name:\\tAsha\\nCity:\\tPune")
                """,
            ),
            sec(
                "Indexing and negative indices",
                """
                Each character has a position called an **index**, starting at **0** on the left. `s[0]` is the first character and `s[len(s) - 1]` is the last.

                Python also counts from the right with **negative indices**: `s[-1]` is the last character, `s[-2]` the second-to-last, and so on. This is much simpler than `s[len(s) - 1]`.

                ```
                 P   Y   T   H   O   N
                 0   1   2   3   4   5
                -6  -5  -4  -3  -2  -1
                ```

                Asking for an index that doesn't exist, such as `s[10]` on a 6-letter word, raises an `IndexError`. Strings are **immutable**: you can read `s[0]`, but `s[0] = "J"` raises a `TypeError`. To "change" a string, build a new one.
                """,
                """
                word = "PYTHON"
                word[0]     # 'P'
                word[-1]    # 'N'
                word[2]     # 'T'
                # word[0] = "J"   -> TypeError: strings are immutable
                new = "J" + word[1:]   # 'JYTHON'
                """,
            ),
            sec(
                "Slicing [start:stop:step]",
                """
                A **slice** extracts a part of a string: `s[start:stop:step]`.

                - `start` is included and `stop` is **not** (just like `range`).
                - Leave out `start` to begin at 0, and leave out `stop` to go to the end.
                - `step` jumps over characters; a negative step walks backwards.

                Handy patterns: `s[:3]` gives the first 3 characters, `s[-4:]` the last 4 (perfect for masking card numbers), `s[::2]` every second character, and `s[::-1]` the whole string **reversed**, which makes a palindrome check one line.

                Unlike indexing, slicing never raises an error for out-of-range values: `"abc"[1:100]` simply gives `"bc"`.
                """,
                """
                s = "MUMBAI-EXPRESS"
                s[0:6]      # 'MUMBAI'
                s[7:]       # 'EXPRESS'
                s[-7:]      # 'EXPRESS'
                s[::2]      # every 2nd char
                s[::-1]     # reversed
                """,
            ),
            sec(
                "Operators and common methods",
                """
                `+` joins strings (concatenation), `*` repeats them, and `in` checks for a substring. String **methods** always return a **new** string, because the original can't change:

                - case: `upper()`, `lower()`, `title()`, `capitalize()`
                - cleaning: `strip()` removes spaces from both ends (`lstrip`, `rstrip` for one side)
                - searching: `find(sub)` gives the index or `-1`, `count(sub)`, `startswith()`, `endswith()`
                - changing: `replace(old, new)`
                - splitting and joining: `"a,b,c".split(",")` gives a list, and `"-".join(list)` glues a list together
                - testing: `isdigit()`, `isalpha()`, `isspace()`

                Chaining is common: `name.strip().title()` cleans and formats in one go.
                """,
                """
                city = "  new delhi  "
                city.strip().title()          # 'New Delhi'
                "chai" + "-" * 3              # 'chai---'
                "a,b,c".split(",")            # ['a', 'b', 'c']
                " | ".join(["idli", "dosa"])  # 'idli | dosa'
                "banana".count("a")           # 3
                """,
            ),
            sec(
                "f-strings: formatting made easy",
                """
                An **f-string** starts with `f` before the quote. Anything inside `{ }` is evaluated and inserted into the text:

                `f"{name} scored {marks} marks"`

                After a colon you can add a **format spec**:

                - `{price:.2f}`: 2 decimal places
                - `{amount:,}`: thousands separators
                - `{name:<10}` / `{name:>10}` / `{name:^10}`: left, right or centre in 10 characters
                - `{n:05}`: pad with zeros to 5 digits
                - `{ratio:.1%}`: show as a percentage

                f-strings are faster and far more readable than joining pieces with `+` and `str()`. Python 3.8 added `{x=}`, which prints the name and the value together, a great debugging trick.
                """,
                """
                name, marks, price = "Asha", 91, 1499.5
                f"{name} scored {marks}"      # 'Asha scored 91'
                f"Rs {price:.2f}"             # 'Rs 1499.50'
                f"{1234567:,}"                # '1,234,567'
                f"{7:03}"                     # '007'
                f"{marks=}"                   # 'marks=91'
                """,
            ),
        ],
        [
            "Strings are sequences of characters in quotes; `len()` counts them.",
            "Indexing starts at 0; negative indices count from the end (`s[-1]` is the last character).",
            "Slices `s[start:stop:step]` exclude `stop`; `s[::-1]` reverses a string.",
            "Strings are immutable: methods return new strings and never change the original.",
            "`split()` turns a string into a list; `join()` turns a list into a string.",
            "`find()` returns -1 when not found; `index()` raises a `ValueError`.",
            "f-strings with format specs (`:.2f`, `:,`, `:>10`) produce clean output.",
        ],
        [
            "Trying to change a character with `s[0] = \"X\"`, which raises `TypeError` because strings are immutable.",
            "Calling `name.upper()` without saving the result; the original string is unchanged.",
            "Joining a number with `+`, as in `\"Age: \" + 20`; use an f-string or `str()`.",
            "Forgetting that the stop index of a slice is excluded, so `s[0:3]` gives only 3 characters.",
            "Writing Windows paths like `\"C:\\new\"` where `\\n` becomes a newline; use a raw string.",
        ],
    ),
    [
        ex(
            "Indexing and slicing a train number",
            '''
            train = "12951-MUMBAI RAJDHANI"

            print("First character:", train[0])
            print("Last character:", train[-1])
            print("Train number:", train[:5])
            print("Train name:", train[6:])
            print("Last 8 characters:", train[-8:])
            print("Every 3rd character:", train[::3])
            print("Length:", len(train))
            ''',
            """
            Index `0` is the first character and `-1` the last. `train[:5]` takes positions 0 to 4 (the stop index 5 is excluded), and `train[6:]` starts after the dash and goes to the end. Negative slices like `[-8:]` count from the right, and a step of 3 picks every third character.
            """,
        ),
        ex(
            "Cleaning and formatting user input",
            '''
            raw_name = "   aRJun   mEHTA  "
            raw_email = " Arjun.Mehta@Example.COM "

            name = raw_name.strip().title()
            email = raw_email.strip().lower()
            print(f"Name: '{name}'")
            print(f"Email: '{email}'")
            print("Gmail user?", email.endswith("@gmail.com"))
            print("Position of @:", email.find("@"))
            print("Username:", email[:email.find("@")])
            print("Shouting:", name.upper().replace(" ", "_"))
            ''',
            """
            `strip()` removes spaces at both ends, `title()` capitalises each word and `lower()` normalises an email. Each method returns a **new** string, so we save the result. `find("@")` gives the index of `@`, and slicing up to it extracts the username. Chaining `upper().replace(...)` applies one method after another.
            """,
        ),
        ex(
            "split, join and count: word statistics",
            '''
            sentence = "India won the match and India won the series"

            words = sentence.split()
            print("Words:", words)
            print("Number of words:", len(words))
            print("'India' appears", sentence.count("India"), "times")
            print("Joined with dashes:", "-".join(words[:4]))

            csv_line = "Asha,21,Pune,BCA"
            name, age, city, course = csv_line.split(",")
            print(f"{name} ({age}) studies {course} in {city}")
            ''',
            """
            `split()` with no argument breaks the sentence on spaces into a list of words. `count()` counts how many times a substring appears. `"-".join(...)` glues a list back into one string with dashes between. Splitting a comma-separated line and unpacking it into four variables is how simple CSV data is read.
            """,
        ),
        ex(
            "Palindrome check and an f-string bill",
            '''
            def is_palindrome(text):
                cleaned = text.replace(" ", "").lower()
                return cleaned == cleaned[::-1]

            for t in ["Madam", "Never odd or even", "Python"]:
                print(f"{t!r:22} palindrome? {is_palindrome(t)}")

            items = [("Notebook", 3, 45.0), ("Pen", 10, 12.5), ("Geometry box", 1, 249.0)]
            total = 0
            for name, qty, price in items:
                line = qty * price
                total += line
                print(f"{name:<14}{qty:>3} x {price:>7.2f} = {line:>8.2f}")
            print(f"{'TOTAL':<14}{total:>24,.2f}")
            ''',
            """
            `is_palindrome` removes spaces, lowercases the text and compares it with its reverse `[::-1]`. In the bill, format specs align the columns: `<14` pads names on the left, `>7.2f` right-aligns prices with 2 decimals and `,` adds a thousands separator. `!r` shows the text with quotes.
            """,
        ),
    ],
    [
        mcq(
            'What is `"KOLKATA"[-3]`?',
            ["'A'", "'T'", "'K'", "'O'"],
            "'A'",
            "Counting from the right, `-1` is the final A, `-2` is T and `-3` is the A before it (K-O-L-K-A-T-A).",
        ),
        mcq(
            'What does `"Python"[1:4]` return?',
            ["'yth'", "'Pyth'", "'ytho'", "'pyt'"],
            "'yth'",
            "The slice starts at index 1 (`y`) and stops **before** index 4, giving the characters at positions 1, 2 and 3.",
        ),
        mcq(
            "Why does `s = \"chai\"; s[0] = \"C\"` fail?",
            ["Strings are immutable", "Index 0 doesn't exist", "C must be lowercase", "You must use s.set(0, 'C')"],
            "Strings are immutable",
            "Strings can't be changed in place. Build a new string instead: `s = \"C\" + s[1:]`.",
        ),
        mcq(
            'What does `"mango".find("x")` return?',
            ["-1", "0", "None", "It raises ValueError"],
            "-1",
            "`find()` returns -1 when the substring isn't found. `index()` would raise a `ValueError` instead.",
        ),
        out(
            "What is printed?",
            '''
            word = "level"
            print(word == word[::-1], word.upper().count("L"))
            ''',
            "`level` reversed is still `level`, so the comparison is True. In `LEVEL` the letter L appears twice.",
        ),
        out(
            "What is the output?",
            '''
            city = "  Bengaluru "
            parts = city.strip().split("u")
            print(parts)
            ''',
            "`strip()` gives `\"Bengaluru\"`. Splitting on `u` cuts it at each u, and the final u leaves an empty string at the end.",
        ),
        out(
            "What does this print?",
            '''
            price = 1234.5
            qty = 3
            print(f"Total: Rs {price * qty:,.2f}")
            ''',
            "`1234.5 * 3` is 3703.5. The format spec `,.2f` adds a thousands comma and exactly two decimal places.",
        ),
        fill(
            "Fill in the slice that reverses the string.",
            '''
            name = "Ravi"
            print(name[____])
            ''',
            "::-1",
            "Leaving start and stop empty with a step of -1 walks through the whole string backwards: `ivaR`.",
        ),
        fill(
            "Fill in the method that removes the spaces at both ends.",
            '''
            raw = "   7894561230   "
            phone = raw.____()
            print(len(phone))
            ''',
            "strip",
            "`strip()` returns a copy without leading and trailing whitespace, so the length becomes 10.",
        ),
        fill(
            "Fill in the method that combines the list into `idli, dosa, vada`.",
            '''
            menu = ["idli", "dosa", "vada"]
            print(", ".____(menu))
            ''',
            "join",
            "`separator.join(list)` glues the list items into one string with the separator between them.",
        ),
    ],
    [
        iv(
            "basic",
            "Why are strings immutable in Python?",
            """
            Once created, a string object can't be changed. Methods such as `upper()` or `replace()` return a **new** string. Reasons:

            - **Safety**: strings can be shared freely without one part of the program changing another's data.
            - **Hashability**: immutable strings can be dictionary keys and set members, because their hash never changes.
            - **Performance**: Python can cache and reuse common strings (interning).

            ```python
            s = "chai"
            t = s.upper()   # s is still "chai"
            ```

            💡 Interview tip: linking immutability to "can be a dict key" is the insight interviewers want to hear.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `find()` and `index()`?",
            """
            Both return the position of the first occurrence of a substring. The difference is what happens when it's **not found**:

            - `find()` returns **-1**
            - `index()` raises a **ValueError**

            ```python
            "mango".find("x")    # -1
            "mango".index("x")   # ValueError
            ```

            Use `find()` when "not found" is a normal case you'll check with `if`, and `index()` when it would be a bug. Both have right-side versions, `rfind()` and `rindex()`.

            💡 Interview tip: add that `in` is the simplest choice if you only need a yes/no answer.
            """,
        ),
        iv(
            "basic",
            "How do you reverse a string in Python?",
            """
            The idiomatic way is slicing with a step of -1:

            ```python
            s = "Python"
            s[::-1]               # 'nohtyP'
            "".join(reversed(s))  # same result
            ```

            `reversed()` returns an iterator, so it needs `"".join()` to become a string again. Slicing is the shortest and fastest. There's no `s.reverse()` method, because strings are immutable.

            💡 Interview tip: follow up with the palindrome check `s == s[::-1]`; it's the usual next question.
            """,
        ),
        iv(
            "basic",
            "What are the different ways to format strings in Python?",
            """
            1. **f-strings** (Python 3.6+): `f"{name} is {age}"`, the recommended way, fast and readable.
            2. **`str.format()`**: `"{} is {}".format(name, age)`.
            3. **`%` formatting**: `"%s is %d" % (name, age)`, the old C style.
            4. **Concatenation**: `name + " is " + str(age)`, verbose and error-prone.

            All support format specs such as `.2f`, but f-strings put the expression right where it's used.

            💡 Interview tip: mention `f"{x=}"` (3.8+) for quick debugging; it's a nice modern touch.
            """,
        ),
        iv(
            "intermediate",
            "Why is `''.join(list)` preferred over `+=` in a loop to build a string?",
            """
            Because strings are immutable, each `s += piece` creates a **brand-new string** and copies everything so far, which can make building a long string O(n²). `"".join(pieces)` calculates the total size once and copies each piece once, so it's O(n).

            ```python
            parts = []
            for i in range(5):
                parts.append(str(i))
            result = "-".join(parts)   # '0-1-2-3-4'
            ```

            CPython sometimes optimises `+=`, but you shouldn't rely on it.

            💡 Interview tip: say "join is linear, repeated += can be quadratic"; using complexity words lands well.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `split()` and `split(' ')`?",
            """
            `split()` with **no argument** splits on any run of whitespace (spaces, tabs, newlines) and ignores leading and trailing whitespace, so you never get empty strings. `split(" ")` splits on **every single space**, so repeated spaces produce empty strings:

            ```python
            "a  b ".split()      # ['a', 'b']
            "a  b ".split(" ")   # ['a', '', 'b', '']
            ```

            `maxsplit` limits the number of splits: `"k=v=x".split("=", 1)` gives `['k', 'v=x']`.

            💡 Interview tip: this difference causes real bugs when parsing user input, so mention that context.
            """,
        ),
        iv(
            "intermediate",
            "What are raw strings and when do you use them?",
            """
            A raw string, prefixed with `r`, treats backslashes as ordinary characters instead of escape sequences:

            ```python
            print("C:\\\\new")   # needs a double backslash
            print(r"C:\\new")    # raw string, prints C:\\new
            ```

            Use them for **Windows paths** and **regular expressions**, where backslashes are common (`r"\\d{10}"`). One catch: a raw string can't end with a single backslash.

            💡 Interview tip: mention regex patterns; that's where raw strings matter most in real code.
            """,
        ),
        iv(
            "intermediate",
            "How would you check if two strings are anagrams?",
            """
            Two words are anagrams if they contain the same letters in any order ("listen" and "silent"). Normalise them, then compare:

            ```python
            def is_anagram(a, b):
                a = a.replace(" ", "").lower()
                b = b.replace(" ", "").lower()
                return sorted(a) == sorted(b)
            ```

            Sorting is O(n log n). An O(n) alternative compares letter counts with `collections.Counter(a) == Counter(b)`.

            💡 Interview tip: give the sorted version first, then offer `Counter` as the optimisation; it shows you think in steps.
            """,
        ),
        iv(
            "advanced",
            "What is string interning in Python?",
            """
            **Interning** means storing only one copy of certain strings and reusing it. CPython automatically interns identifier-like strings (such as variable names) and many compile-time constants, so two equal literals may be the **same object**:

            ```python
            a = "pylearn"; b = "pylearn"
            a is b   # often True, but not guaranteed
            ```

            Strings built at run time usually aren't interned. `sys.intern()` forces it, which can save memory and speed up dictionary lookups on repeated keys. Never rely on `is` to compare strings; use `==`.

            💡 Interview tip: end by saying "use == for strings"; interviewers want to hear that you won't rely on interning.
            """,
        ),
        iv(
            "advanced",
            "How are strings stored internally in Python 3?",
            """
            Python 3 strings are sequences of **Unicode code points**. Since PEP 393 (Python 3.3), CPython uses a **flexible representation**: each string is stored with 1, 2 or 4 bytes per character, depending on the widest character it contains. Pure ASCII text uses 1 byte per character, while text with emoji uses 4.

            Encoding converts between `str` and raw `bytes`: `"₹".encode("utf-8")` gives `b'\\xe2\\x82\\xb9'` (3 bytes), and `.decode()` reverses it.

            💡 Interview tip: mention the str/bytes split and UTF-8; it's essential knowledge for files and networking.
            """,
        ),
    ],
    [
        prob(
            "str-mask-card",
            "Mask a card number",
            "easy",
            """
            Write `mask_card(number)` that hides all but the **last 4** characters of a card number string with `*`.

            **Example:** `mask_card("4532015112830366")` returns `"************0366"`. If the string has 4 or fewer characters, return it unchanged.
            """,
            "mask_card",
            '''
            def mask_card(number):
                """Return number with all but the last 4 characters replaced by *."""
                return number
            ''',
            [
                ('("4532015112830366",)', "'************0366'"),
                ('("12345",)', "'*2345'"),
                ('("1234",)', "'1234'"),
                ('("",)', "''"),
                ('("98",)', "'98'"),
            ],
            [
                "`number[-4:]` gives the last 4 characters.",
                "`\"*\" * k` repeats the star k times; k is `len(number) - 4` (never below 0).",
            ],
            '''
            def mask_card(number):
                """Return number with all but the last 4 characters replaced by *."""
                hidden = max(len(number) - 4, 0)       # how many characters to hide
                return "*" * hidden + number[hidden:]  # stars + visible tail
            ''',
        ),
        prob(
            "str-count-vowels",
            "Count the vowels",
            "medium",
            """
            Write `count_vowels(text)` that returns how many vowels (`a, e, i, o, u`, upper or lower case) are in `text`.

            **Example:** `count_vowels("PyLearn Education")` returns `7`.
            """,
            "count_vowels",
            '''
            def count_vowels(text):
                """Return the number of vowels in text (case-insensitive)."""
                return 0
            ''',
            [
                ('("PyLearn Education",)', "7"),
                ('("rhythm",)', "0"),
                ('("",)', "0"),
                ('("AEIOU aeiou",)', "10"),
                ('("Incredible India! 2026",)', "7"),
            ],
            [
                "Convert the text to lowercase first so you only check five letters.",
                "Loop over each character and test `if ch in \"aeiou\":`.",
            ],
            '''
            def count_vowels(text):
                """Return the number of vowels in text (case-insensitive)."""
                count = 0
                for ch in text.lower():     # lowercase so 'A' and 'a' match
                    if ch in "aeiou":
                        count += 1
                return count
            ''',
        ),
        prob(
            "str-compress",
            "String compression",
            "hard",
            """
            Write `compress(s)` that replaces runs of the same character with the character followed by the run length.

            **Examples:**
            - `compress("aaabccdddd")` returns `"a3b1c2d4"`
            - `compress("")` returns `""`

            If the compressed string is **not shorter** than the original, return the original instead.
            """,
            "compress",
            '''
            def compress(s):
                """Return the run-length compressed form of s if it is shorter."""
                return s
            ''',
            [
                ('("aaabccdddd",)', "'a3b1c2d4'"),
                ('("abc",)', "'abc'"),
                ('("",)', "''"),
                ('("zzzzzzzzzzzz",)', "'z12'"),
                ('("aabb",)', "'aabb'"),
            ],
            [
                "Walk through the string keeping the current character and a counter; when the character changes, save `char + str(count)`.",
                "Don't forget to save the last run after the loop, then compare lengths.",
            ],
            '''
            def compress(s):
                """Return the run-length compressed form of s if it is shorter."""
                if not s:
                    return s
                parts = []
                current, count = s[0], 1
                for ch in s[1:]:
                    if ch == current:
                        count += 1                     # same run continues
                    else:
                        parts.append(f"{current}{count}")
                        current, count = ch, 1         # start a new run
                parts.append(f"{current}{count}")      # save the final run
                result = "".join(parts)
                return result if len(result) < len(s) else s
            ''',
        ),
    ],
    [
        "Confused by a slice? Tell me the string and the slice and I'll walk you through the indices.",
        "Got 'str object does not support item assignment'? Ask me how to build a new string instead.",
        "Ask me which string method fits your task: cleaning, searching or splitting.",
        "Stuck on f-string formatting? Describe the output you want and I'll hint at the format spec.",
    ],
)
