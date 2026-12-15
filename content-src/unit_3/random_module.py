"""Unit III, topic 17: The random module."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    3,
    theory(
        """
        Games roll dice, quiz apps shuffle questions, websites send one-time passwords (OTPs), and simulations need unpredictable data. Python's built-in **`random`** module generates random numbers and makes random choices. You'll also learn **`seed()`**, the trick that makes "random" results repeatable, which is essential for testing.
        """,
        [
            sec(
                "Random numbers: random, randint, uniform",
                """
                Import the module with `import random`, then:

                - `random.random()` returns a float in the range **[0.0, 1.0)**: 0 is possible, 1 never is.
                - `random.randint(a, b)` returns a whole number from `a` to `b`, **including both ends**, perfect for a dice roll: `randint(1, 6)`.
                - `random.randrange(start, stop, step)` works like `range()`, so `stop` is excluded: `randrange(0, 100, 5)` gives a multiple of 5 below 100.
                - `random.uniform(a, b)` returns a random **float** between `a` and `b`, such as a random temperature or price.

                Each call gives a new value. The numbers aren't truly random: they come from a deterministic algorithm called the **Mersenne Twister**, which is "pseudo-random" but statistically good enough for games and simulations.
                """,
                """
                import random
                random.random()          # e.g. 0.6394...
                random.randint(1, 6)     # 1, 2, 3, 4, 5 or 6
                random.randrange(0, 10, 2)   # 0, 2, 4, 6 or 8
                random.uniform(20, 35)   # e.g. 27.83...
                """,
            ),
            sec(
                "Choosing from sequences: choice, choices, sample",
                """
                - `random.choice(seq)` picks **one** item from a list, tuple or string: a random quiz question or player.
                - `random.choices(seq, k=n)` picks `n` items **with replacement**, so the same item can appear more than once. It also accepts `weights=` to make some items more likely, like a loaded die.
                - `random.sample(seq, k)` picks `k` **different** items **without replacement**, like drawing raffle winners. `k` can't exceed the length of the sequence.

                Rule of thumb: use `sample` when repeats aren't allowed (lottery winners, selecting a team) and `choices` when they are (rolling a die several times, generating a password).

                All of these raise an error on an empty sequence: `IndexError` for `choice` and `ValueError` for `sample`.
                """,
                """
                team = ["Asha", "Ravi", "Meena", "Kabir", "Zoya"]
                random.choice(team)              # one player
                random.choices("HT", k=5)        # 5 coin flips, repeats allowed
                random.sample(team, 2)           # 2 different winners
                """,
            ),
            sec(
                "shuffle: reordering in place",
                """
                `random.shuffle(lst)` puts a list's items in a random order **in place**: it changes the original list and returns `None`, just like `list.sort()`.

                - Writing `deck = random.shuffle(deck)` is a classic bug: `deck` becomes `None`.
                - `shuffle` needs a **mutable** sequence, so it fails on a tuple or a string.
                - To get a shuffled **copy** and keep the original, use `random.sample(lst, len(lst))`.

                Typical uses: shuffling quiz questions so every student gets a different order, dealing cards, or randomising the order of songs in a playlist.
                """,
                """
                questions = ["Q1", "Q2", "Q3", "Q4"]
                random.shuffle(questions)        # changes the list, returns None
                print(questions)                 # e.g. ['Q3', 'Q1', 'Q4', 'Q2']
                copy = random.sample(questions, len(questions))
                """,
            ),
            sec(
                "seed(): repeatable randomness",
                """
                The generator produces a long sequence of numbers starting from an internal state. `random.seed(42)` sets that starting state, so **the same seed always gives the same sequence** of results, on any computer running the same Python version.

                Why would you want "random" to be predictable?

                - **Testing and debugging**: a bug that appears with random data can be reproduced exactly.
                - **Teaching**: every example on this page calls `random.seed(42)` so that the output you see when you press Run matches the expected output, character for character.
                - **Fair experiments**: data science uses fixed seeds so others can reproduce the results.

                Without a seed, Python seeds from the operating system, so each run differs. The number 42 is just a popular choice; any integer works.
                """,
                """
                random.seed(42)
                print(random.randint(1, 100))    # always the same number
                random.seed(42)
                print(random.randint(1, 100))    # the same again
                """,
            ),
            sec(
                "Security: random vs secrets",
                """
                The `random` module is **predictable** by design: if someone learns the internal state (or the seed), they can predict every future number. That's fine for games and simulations, but **dangerous for security**.

                For OTPs, passwords, reset links and tokens, use the **`secrets`** module instead, which uses the operating system's cryptographically secure generator:

                - `secrets.randbelow(10)`: a secure random digit
                - `secrets.choice(alphabet)`: a secure random character
                - `secrets.token_hex(16)`: a secure random token string

                In this topic's OTP example we use `random` with a seed so the output is repeatable for learning; in a real banking or login app you would use `secrets`, and you'd never seed it.
                """,
                """
                import secrets
                otp = "".join(secrets.choice("0123456789") for _ in range(6))
                token = secrets.token_hex(8)      # e.g. '9f1c2b...'
                """,
            ),
        ],
        [
            "`random()` gives a float in [0, 1); `uniform(a, b)` gives a float between a and b.",
            "`randint(a, b)` includes both ends; `randrange()` excludes the stop value like `range()`.",
            "`choice` picks one item; `choices(k=n)` picks with repeats; `sample(k)` picks without repeats.",
            "`shuffle()` reorders a list in place and returns `None`.",
            "`seed(n)` makes the sequence repeatable, which is essential for tests and examples.",
            "`random` is predictable, so use the `secrets` module for OTPs, passwords and tokens.",
        ],
        [
            "Writing `items = random.shuffle(items)`, which sets `items` to `None`.",
            "Expecting `randint(1, 6)` to exclude 6; both ends are included.",
            "Using `sample` with k larger than the list, which raises `ValueError`.",
            "Generating OTPs or passwords with `random` instead of `secrets` in real applications.",
            "Seeding inside a loop with the same value, so every iteration produces the same number.",
        ],
    ),
    [
        ex(
            "Random numbers with a fixed seed",
            '''
            import random

            random.seed(42)          # same seed -> same output on every run
            print("random():", round(random.random(), 4))
            print("Dice roll:", random.randint(1, 6))
            print("Multiple of 5 below 100:", random.randrange(0, 100, 5))
            print("Temperature:", round(random.uniform(20, 35), 1))

            random.seed(42)          # reset -> the sequence starts again
            print("random() again:", round(random.random(), 4))
            ''',
            """
            `seed(42)` fixes the starting point, so these "random" values are the same every time you press Run, which is why they can match the expected output. Calling `seed(42)` again restarts the sequence, so the first `random()` value repeats exactly.
            """,
        ),
        ex(
            "choice, choices and sample",
            '''
            import random
            random.seed(42)

            team = ["Asha", "Ravi", "Meena", "Kabir", "Zoya", "Arjun"]
            print("Captain:", random.choice(team))
            print("5 coin tosses:", random.choices(["Heads", "Tails"], k=5))
            print("Raffle winners:", random.sample(team, 3))

            loaded = random.choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 5], k=10)
            print("Loaded die:", loaded)
            print("Sixes:", loaded.count(6))
            ''',
            """
            `choice` picks one player. `choices` draws with replacement, so a result can repeat (useful for coin tosses). `sample` draws three **different** winners. With `weights`, six is five times as likely as each other face, so it appears more often in the ten rolls.
            """,
        ),
        ex(
            "Dice game: who rolls higher?",
            '''
            import random
            random.seed(7)

            scores = {"Asha": 0, "Ravi": 0}
            for round_no in range(1, 6):
                a, r = random.randint(1, 6), random.randint(1, 6)
                if a > r:
                    scores["Asha"] += 1
                    result = "Asha"
                elif r > a:
                    scores["Ravi"] += 1
                    result = "Ravi"
                else:
                    result = "Tie"
                print(f"Round {round_no}: Asha {a} vs Ravi {r} -> {result}")
            print("Final score:", scores)
            ''',
            """
            Each round rolls two dice with `randint(1, 6)` and compares them. The dictionary keeps the score. Because of `seed(7)`, the rolls are the same on every run, so the expected output is repeatable. Change the seed to play a different game.
            """,
        ),
        ex(
            "Shuffle quiz questions and make an OTP",
            '''
            import random
            random.seed(42)

            questions = ["What is a list?", "Define a tuple.", "What does len() do?", "Explain range()."]
            shuffled = random.sample(questions, len(questions))   # copy, original kept
            random.shuffle(questions)                             # in place, returns None
            print("Shuffled copy:", shuffled)
            print("Shuffled in place:", questions)

            otp = "".join(random.choice("0123456789") for _ in range(6))
            print("Demo OTP:", otp, "| length:", len(otp))
            print("shuffle returns:", random.shuffle([1, 2, 3]))
            ''',
            """
            `sample(lst, len(lst))` returns a shuffled **copy**, while `shuffle` reorders the list itself and returns `None`. The OTP joins six random digits into a string. This seeded version is only for learning; a real OTP must come from the `secrets` module and must never be seeded.
            """,
        ),
    ],
    [
        mcq(
            "Which call can return 6 as a possible dice roll?",
            ["random.randint(1, 6)", "random.randrange(1, 6)", "random.random() * 6", "random.choice(range(1, 6))"],
            "random.randint(1, 6)",
            "`randint` includes both ends. `randrange(1, 6)` and `range(1, 6)` stop at 5, and `random() * 6` gives floats below 6.",
        ),
        mcq(
            "You need 3 different prize winners from a list. Which function fits?",
            ["random.sample(names, 3)", "random.choices(names, k=3)", "random.choice(names)", "random.shuffle(names, 3)"],
            "random.sample(names, 3)",
            "`sample` picks without replacement, so the winners are distinct. `choices` could pick the same person twice.",
        ),
        mcq(
            "What does `random.seed(42)` do?",
            [
                "Makes the following random results repeatable",
                "Generates the number 42",
                "Makes the numbers truly random",
                "Limits numbers to below 42",
            ],
            "Makes the following random results repeatable",
            "Seeding sets the generator's starting state, so the same seed always produces the same sequence of results.",
        ),
        mcq(
            "Which module should generate a real login OTP?",
            ["secrets", "random", "math", "time"],
            "secrets",
            "`random` is predictable. `secrets` uses the operating system's cryptographically secure generator, as security code requires.",
        ),
        out(
            "What is printed?",
            '''
            import random
            random.seed(1)
            a = random.randint(1, 100)
            random.seed(1)
            b = random.randint(1, 100)
            print(a == b)
            ''',
            "Re-seeding with the same value restarts the identical sequence, so both calls produce the same number.",
        ),
        out(
            "What is the output?",
            '''
            import random
            cards = [1, 2, 3]
            result = random.shuffle(cards)
            print(result, sorted(cards))
            ''',
            "`shuffle` returns `None` and changes the list in place. Sorting it back always gives `[1, 2, 3]`, whatever the shuffle did.",
        ),
        out(
            "What does this print?",
            '''
            import random
            random.seed(5)
            picks = random.sample(range(1, 50), 6)
            print(len(picks), len(set(picks)), all(1 <= p < 50 for p in picks))
            ''',
            "`sample` returns 6 numbers, all different (so the set also has 6), and every one comes from `range(1, 50)`, so all are between 1 and 49.",
        ),
        fill(
            "Fill in the function that picks one random item.",
            '''
            import random
            random.seed(3)
            menu = ["idli", "dosa", "poha"]
            print(random.____(menu) in menu)
            ''',
            "choice",
            "`random.choice(seq)` returns a single random element, which is always in the menu.",
        ),
        fill(
            "Fill in the call that makes the results repeatable.",
            '''
            import random
            random.____(42)
            x = random.random()
            random.seed(42)
            print(x == random.random())
            ''',
            "seed",
            "`random.seed(42)` fixes the starting state, so after re-seeding the same value comes out again.",
        ),
        fill(
            "Fill in the function that reorders the list in place.",
            '''
            import random
            random.seed(9)
            deck = list(range(10))
            random.____(deck)
            print(sorted(deck) == list(range(10)))
            ''',
            "shuffle",
            "`shuffle` rearranges the list itself. It still contains the same ten numbers, so sorting gives the original order back.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between `randint()` and `randrange()`?",
            """
            - `random.randint(a, b)` returns an integer with **both ends included**: `randint(1, 6)` can be 6.
            - `random.randrange(start, stop[, step])` follows `range()` rules: **stop is excluded**, and a step is allowed. `randrange(0, 10, 2)` gives 0, 2, 4, 6 or 8.

            In fact, `randint(a, b)` is just `randrange(a, b + 1)`.

            💡 Interview tip: mention that `randint(a, b) == randrange(a, b+1)`; it shows you understand the relationship.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `choice`, `choices` and `sample`?",
            """
            - `choice(seq)`: **one** random element.
            - `choices(seq, weights=None, k=1)`: a list of `k` elements **with replacement** (repeats possible), optionally weighted.
            - `sample(seq, k)`: a list of `k` **unique** elements **without replacement**; `k` must not exceed `len(seq)`.

            ```python
            random.choices("HT", k=3)        # e.g. ['H', 'H', 'T']
            random.sample(range(1, 50), 6)   # lottery numbers
            ```

            💡 Interview tip: frame it as "with vs without replacement"; that's the statistician's language interviewers like.
            """,
        ),
        iv(
            "basic",
            "Why does `random.shuffle()` return None?",
            """
            `shuffle` modifies the list **in place**, like `list.sort()`. Python's convention is that functions which mutate their argument return `None`, to make it clear that nothing new was created. So `deck = random.shuffle(deck)` sets `deck` to `None`.

            For a shuffled copy, use `random.sample(deck, len(deck))`. `shuffle` also requires a mutable sequence, so it can't shuffle a tuple or string directly.

            💡 Interview tip: connect it to the "mutators return None" convention; it shows you know Python's design philosophy.
            """,
        ),
        iv(
            "basic",
            "What does seeding a random number generator mean?",
            """
            A pseudo-random generator computes each number from an internal state. **Seeding** sets that state to a known starting point. The same seed produces the same sequence every time:

            ```python
            random.seed(42)
            random.random()   # always 0.6394...
            ```

            It's used for reproducible tests, debugging, simulations and machine-learning experiments. Without an explicit seed, Python seeds from the OS (or the time), so runs differ.

            💡 Interview tip: give the ML example (fixed seeds for reproducible results); it shows awareness beyond basic Python.
            """,
        ),
        iv(
            "intermediate",
            "Is Python's random module truly random?",
            """
            No. It's **pseudo-random**: the numbers come from the **Mersenne Twister** algorithm, which is completely determined by its state. It has excellent statistical properties and a huge period (2¹⁹⁹³⁷ - 1), but after observing 624 consecutive 32-bit outputs, an attacker can reconstruct the state and predict every future value.

            That makes it ideal for simulations and games, and unsuitable for passwords, tokens and OTPs. For those, use `secrets` or `os.urandom()`.

            💡 Interview tip: the "624 outputs" fact is a memorable, concrete reason not to use `random` for security.
            """,
        ),
        iv(
            "intermediate",
            "How would you generate a secure random password in Python?",
            """
            Use the `secrets` module, which draws from the OS's cryptographically secure source:

            ```python
            import secrets, string
            alphabet = string.ascii_letters + string.digits + "!@#$%"
            password = "".join(secrets.choice(alphabet) for _ in range(12))
            ```

            For tokens and reset links, `secrets.token_urlsafe(16)` or `secrets.token_hex(16)` is simpler. Never use `random` (it's predictable) and never seed `secrets`.

            💡 Interview tip: mentioning `token_urlsafe` for password-reset links shows real web-security awareness.
            """,
        ),
        iv(
            "intermediate",
            "How do you pick items with different probabilities?",
            """
            Pass `weights` (or `cum_weights`) to `random.choices`:

            ```python
            prizes = ["Gold", "Silver", "Bronze"]
            random.choices(prizes, weights=[1, 3, 6], k=5)
            ```

            Here Bronze is six times as likely as Gold. The weights don't need to add up to 1 or 100; they're relative. `cum_weights` (running totals) is slightly faster for many draws.

            💡 Interview tip: mention that weights are relative, not percentages; it's a common misunderstanding.
            """,
        ),
        iv(
            "intermediate",
            "How do you write tests for code that uses random numbers?",
            """
            - **Seed** the generator in the test (`random.seed(0)`) so results are repeatable.
            - Better: let the function accept a **`random.Random` instance** (dependency injection), and pass a seeded one in tests: `rng = random.Random(42)`.
            - **Mock** the random call (`unittest.mock.patch("random.randint", return_value=6)`) to force specific outcomes.
            - Test **properties** rather than exact values: "the result is between 1 and 6", "the shuffle keeps the same items".

            💡 Interview tip: the injected `random.Random(42)` approach is what experienced engineers prefer; mention it.
            """,
        ),
        iv(
            "advanced",
            "What is `random.Random` and why use separate instances?",
            """
            The module-level functions (`random.randint`, ...) share **one hidden global generator**. `random.Random(seed)` creates an **independent** generator with its own state:

            ```python
            game_rng = random.Random(7)
            ai_rng = random.Random(99)
            game_rng.randint(1, 6)
            ```

            Separate instances keep different parts of a program (or different threads) from disturbing each other's sequences, make reproducibility local rather than global, and make testing easier. `random.SystemRandom()` provides the same API backed by the OS's secure source.

            💡 Interview tip: mention `SystemRandom` as the secure drop-in with the familiar API.
            """,
        ),
        iv(
            "advanced",
            "How would you shuffle a list fairly without using `random.shuffle`?",
            """
            Use the **Fisher-Yates (Knuth) shuffle**: walk from the end of the list, swapping each position with a random earlier (or the same) position:

            ```python
            import random
            def fisher_yates(items):
                for i in range(len(items) - 1, 0, -1):
                    j = random.randint(0, i)
                    items[i], items[j] = items[j], items[i]
            ```

            It's O(n) and every permutation is equally likely. A common wrong version picks `j` from the **whole** list each time, which biases the result. `random.shuffle` implements Fisher-Yates internally.

            💡 Interview tip: pointing out the biased "swap with any position" mistake shows algorithmic depth.
            """,
        ),
    ],
    [
        prob(
            "rand-roll-dice",
            "Roll dice with a seed",
            "easy",
            """
            Write `roll_dice(n, seed)` that calls `random.seed(seed)` and then returns a list of `n` dice rolls made with `random.randint(1, 6)`.

            Because the seed is fixed, the result is always the same. For example, `roll_dice(3, 42)` always returns the same three numbers (`[6, 1, 1]` in Python 3.12).
            """,
            "roll_dice",
            '''
            import random


            def roll_dice(n, seed):
                """Seed the generator, then return n rolls of a six-sided die."""
                return []
            ''',
            [
                ("(3, 42)", "[6, 1, 1]"),
                ("(5, 7)", "[3, 2, 4, 6, 1]"),
                ("(0, 1)", "[]"),
                ("(1, 2024)", "[4]"),
                ("(8, 99)", "[4, 4, 2, 5, 2, 2, 2, 2]"),
            ],
            [
                "Call `random.seed(seed)` before rolling anything.",
                "Use a list comprehension: `[random.randint(1, 6) for _ in range(n)]`.",
            ],
            '''
            import random


            def roll_dice(n, seed):
                """Seed the generator, then return n rolls of a six-sided die."""
                random.seed(seed)                                  # repeatable results
                return [random.randint(1, 6) for _ in range(n)]
            ''',
        ),
        prob(
            "rand-pick-winners",
            "Pick distinct winners",
            "medium",
            """
            Write `pick_winners(names, k, seed)` that returns `k` **different** winners in the order drawn, using `random.sample` after seeding. If `k` is larger than the number of names, return all names in a random order (still seeded). If `k <= 0`, return an empty list.

            **Example:** `pick_winners(["A", "B", "C", "D"], 2, 1)` returns the same two names every time.
            """,
            "pick_winners",
            '''
            import random


            def pick_winners(names, k, seed):
                """Return k distinct names chosen at random (seeded)."""
                return names[:k]
            ''',
            [
                ("(['A', 'B', 'C', 'D'], 2, 1)", "['B', 'C']"),
                ("(['Asha', 'Ravi', 'Meena'], 1, 42)", "['Meena']"),
                ("(['x', 'y'], 0, 5)", "[]"),
                ("(['p', 'q', 'r'], 10, 3)", "['p', 'r', 'q']"),
                ("(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'], 3, 2026)", "['b', 'c', 'e']"),
            ],
            [
                "Clamp k first: `k = min(k, len(names))`, and return `[]` when `k <= 0`.",
                "Seed, then `return random.sample(names, k)`.",
            ],
            '''
            import random


            def pick_winners(names, k, seed):
                """Return k distinct names chosen at random (seeded)."""
                if k <= 0:
                    return []
                k = min(k, len(names))            # can't pick more names than exist
                random.seed(seed)
                return random.sample(names, k)    # without replacement
            ''',
        ),
        prob(
            "rand-monte-carlo",
            "Estimate a probability",
            "hard",
            """
            Write `prob_sum_seven(trials, seed)` that estimates the probability that **two dice add up to 7**: seed the generator, roll two dice `trials` times, count the sevens and return `count / trials` rounded to 3 places. If `trials` is 0, return `0.0`.

            The true answer is 6/36 ≈ 0.167; with enough trials the estimate gets close. Roll the first die and then the second die each trial, both with `random.randint(1, 6)`.
            """,
            "prob_sum_seven",
            '''
            import random


            def prob_sum_seven(trials, seed):
                """Return the estimated probability of rolling a total of 7."""
                return 0.0
            ''',
            [
                ("(1000, 42)", "0.16"),
                ("(10, 1)", "0.1"),
                ("(0, 5)", "0.0"),
                ("(20000, 7)", "0.168"),
                ("(1, 3)", "1.0"),
            ],
            [
                "Seed once at the start, then loop `trials` times rolling `randint(1, 6)` twice per trial.",
                "Guard against dividing by zero when `trials` is 0.",
            ],
            '''
            import random


            def prob_sum_seven(trials, seed):
                """Return the estimated probability of rolling a total of 7."""
                if trials == 0:
                    return 0.0
                random.seed(seed)
                sevens = 0
                for _ in range(trials):
                    first = random.randint(1, 6)
                    second = random.randint(1, 6)
                    if first + second == 7:
                        sevens += 1
                return round(sevens / trials, 3)   # Monte Carlo estimate
            ''',
        ),
    ],
    [
        "Is your output different every run? Ask me where `random.seed()` should go.",
        "Got None after shuffling? Ask me why `shuffle` doesn't return the list.",
        "Unsure between choice, choices and sample? Tell me whether repeats are allowed and I'll hint.",
        "Building an OTP or password? Ask me why `secrets` is safer than `random`.",
    ],
)
