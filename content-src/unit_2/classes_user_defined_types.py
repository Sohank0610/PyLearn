"""Unit II, topic 11: Classes as user-defined data types."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    2,
    theory(
        """
        Python gives you `int`, `str` and `list`, but real programs deal with **bank accounts, students and train tickets**. A **class** lets you create your own data type that bundles the data (attributes) and the actions (methods) that belong together. This is the heart of **object-oriented programming (OOP)**.
        """,
        [
            sec(
                "Why classes?",
                """
                Imagine tracking 500 bank accounts with separate variables or parallel lists: `names[i]`, `balances[i]`, `types[i]`. One wrong index and Ravi's money shows up in Asha's account. Functions that change a balance must be handed the right list positions every time.

                A **class** groups everything about one account in one place: its **data** (holder, balance) and its **behaviour** (deposit, withdraw). Each account becomes a single **object** that carries its own data, and code works with `account.deposit(500)` instead of juggling indexes.

                Benefits:

                - **Organisation**: related data and functions live together.
                - **Reuse**: create as many objects as you need from one class.
                - **Safety**: methods can check rules, such as "balance can't go negative".
                - **Modelling**: code mirrors the real world, which makes it easier to understand.
                """,
                """
                # Without a class: parallel lists, easy to mix up
                names = ["Asha", "Ravi"]
                balances = [5000, 1200]

                # With a class: one object per account
                # acc = BankAccount("Asha", 5000)
                # acc.deposit(500)
                """,
            ),
            sec(
                "Class syntax and the __init__ method",
                """
                Define a class with the `class` keyword and a name in **PascalCase**. Inside, functions are called **methods**.

                `__init__` is a special method (a **constructor**) that Python calls automatically when you create an object. It sets up the object's starting data. Its first parameter, conventionally named `self`, is the new object itself, and `self.balance = balance` stores a value **on that object**.

                Create an object by calling the class like a function: `acc = BankAccount("Asha", 5000)`. Python creates an empty object, runs `__init__` with `self` set to it, and hands it back. You never pass `self` yourself; Python fills it in.
                """,
                """
                class BankAccount:
                    def __init__(self, holder, balance=0):
                        self.holder = holder      # instance attribute
                        self.balance = balance

                acc = BankAccount("Asha", 5000)   # __init__ runs here
                acc.holder                        # 'Asha'
                """,
            ),
            sec(
                "Attributes vs methods",
                """
                - **Attributes** are the data stored on an object: `acc.holder`, `acc.balance`. Read and change them with dot notation.
                - **Methods** are functions defined in the class that act on that data. Call them with dot notation and parentheses: `acc.deposit(500)`.

                Inside a method, `self` gives access to the object's attributes and other methods: `self.balance += amount`. A method can also **validate** input before changing anything, for example refusing to withdraw more than the balance.

                Think of attributes as **nouns** (what an object *has*) and methods as **verbs** (what it *does*). A `Student` has `name` and `marks`; it can `add_mark()` and `average()`.
                """,
                """
                class BankAccount:
                    def __init__(self, holder, balance=0):
                        self.holder = holder
                        self.balance = balance

                    def deposit(self, amount):       # method
                        self.balance += amount
                        return self.balance
                """,
            ),
            sec(
                "Class attributes vs instance attributes",
                """
                **Instance attributes** are set on `self` (usually in `__init__`) and belong to **one object**. Each account has its own `balance`.

                **Class attributes** are defined directly in the class body and are **shared by all objects** of that class, such as the bank's name or a common interest rate. Read them via the class (`BankAccount.bank_name`) or via any object.

                Careful: assigning `acc.interest_rate = 5` creates a new **instance** attribute that hides the class one for that object only. Change the shared value through the class instead: `BankAccount.interest_rate = 5`. Also avoid mutable class attributes like a list, because every object would share and modify the same list.
                """,
                """
                class BankAccount:
                    bank_name = "PyLearn Bank"     # class attribute (shared)
                    interest_rate = 4.0

                    def __init__(self, holder):
                        self.holder = holder       # instance attribute (own)
                """,
            ),
            sec(
                "A class is a new data type",
                """
                Once defined, your class behaves like any built-in type. `type(acc)` shows `<class '__main__.BankAccount'>`, and `isinstance(acc, BankAccount)` returns `True`, exactly as `isinstance(5, int)` does.

                Objects can be stored in lists and dictionaries, passed to functions and returned from them, just like numbers or strings:

                `accounts = [BankAccount("Asha", 5000), BankAccount("Ravi", 1200)]`

                You can then write code such as `sum(a.balance for a in accounts)`. Later topics add more powers to your types: printing nicely with `__str__`, inheritance, and operator overloading so that `+` and `len()` work on your objects.
                """,
                """
                acc = BankAccount("Asha", 5000)
                type(acc).__name__                  # 'BankAccount'
                isinstance(acc, BankAccount)        # True
                accounts = [acc, BankAccount("Ravi", 1200)]
                sum(a.balance for a in accounts)    # 6200
                """,
            ),
        ],
        [
            "A class is a blueprint for a new data type; objects are created from it.",
            "`__init__` runs automatically when an object is created and sets up its attributes.",
            "`self` is the object the method is working on; Python passes it automatically.",
            "Attributes store an object's data; methods are functions that act on it.",
            "Instance attributes belong to one object; class attributes are shared by all.",
            "Class names use PascalCase: `BankAccount`, `StudentRecord`.",
            "Objects of your class work with `type()`, `isinstance()`, lists and functions like built-in values.",
        ],
        [
            "Forgetting `self` as the first parameter of a method, which raises a `TypeError` when it's called.",
            "Writing `balance = amount` instead of `self.balance = amount`, which creates a throwaway local variable.",
            "Calling a method without parentheses (`acc.deposit`), which only refers to the method.",
            "Changing a shared class attribute through an object, which creates a separate instance attribute instead.",
            "Spelling the constructor `__int__` or `_init_` instead of `__init__`, so it never runs.",
        ],
    ),
    [
        ex(
            "Your first class: BankAccount",
            '''
            class BankAccount:
                def __init__(self, holder, balance=0):
                    self.holder = holder
                    self.balance = balance

                def deposit(self, amount):
                    self.balance += amount
                    print(f"Deposited Rs {amount}. Balance: Rs {self.balance}")

            acc = BankAccount("Asha", 5000)
            print("Holder:", acc.holder, "| Balance:", acc.balance)
            acc.deposit(1500)
            acc.deposit(250)
            print("Final balance:", acc.balance)
            ''',
            """
            `BankAccount("Asha", 5000)` creates an object and runs `__init__`, which stores the holder and the balance on `self`. `acc.deposit(1500)` calls the method; Python passes `acc` as `self`, so `self.balance += amount` updates **this** account's balance.
            """,
        ),
        ex(
            "Methods that check rules",
            '''
            class BankAccount:
                def __init__(self, holder, balance=0):
                    self.holder = holder
                    self.balance = balance

                def withdraw(self, amount):
                    if amount <= 0:
                        return "Amount must be positive"
                    if amount > self.balance:
                        return f"Declined: only Rs {self.balance} available"
                    self.balance -= amount
                    return f"Withdrew Rs {amount}. Balance: Rs {self.balance}"

            acc = BankAccount("Ravi", 2000)
            print(acc.withdraw(500))
            print(acc.withdraw(5000))
            print(acc.withdraw(-50))
            print("Balance is still Rs", acc.balance)
            ''',
            """
            The `withdraw` method protects the data: it refuses negative amounts and withdrawals bigger than the balance, and only changes `self.balance` when the request is valid. This is a key benefit of classes; the rules live next to the data they protect.
            """,
        ),
        ex(
            "Class attributes vs instance attributes",
            '''
            class BankAccount:
                bank_name = "PyLearn Bank"      # shared by every account
                interest_rate = 4.0

                def __init__(self, holder, balance):
                    self.holder = holder         # different for each account
                    self.balance = balance

                def yearly_interest(self):
                    return self.balance * BankAccount.interest_rate / 100

            a = BankAccount("Asha", 10000)
            b = BankAccount("Ravi", 5000)
            print(a.bank_name, "|", b.bank_name)
            print("Interest:", a.yearly_interest(), b.yearly_interest())

            BankAccount.interest_rate = 5.0       # change for everyone
            print("New interest:", a.yearly_interest(), b.yearly_interest())
            print(a.holder, "has", a.balance, "|", b.holder, "has", b.balance)
            ''',
            """
            `bank_name` and `interest_rate` are defined in the class body, so every account shares them. `holder` and `balance` are set on `self`, so each account has its own. Changing `BankAccount.interest_rate` updates the shared value, and both accounts immediately use the new rate.
            """,
        ),
        ex(
            "A class is a new data type",
            '''
            class Ticket:
                def __init__(self, passenger, origin, dest, fare):
                    self.passenger = passenger
                    self.origin = origin
                    self.dest = dest
                    self.fare = fare

                def summary(self):
                    return f"{self.passenger}: {self.origin} -> {self.dest} (Rs {self.fare})"

            tickets = [
                Ticket("Asha", "Pune", "Mumbai", 350),
                Ticket("Ravi", "Delhi", "Agra", 520),
                Ticket("Zoya", "Chennai", "Madurai", 640),
            ]
            for t in tickets:
                print(t.summary())
            print("Type:", type(tickets[0]).__name__, "| isinstance?", isinstance(tickets[0], Ticket))
            print("Total fares: Rs", sum(t.fare for t in tickets))
            ''',
            """
            `Ticket` behaves like a built-in type: we put three objects in a list, loop over them and call a method on each. `type()` and `isinstance()` recognise the new type, and `sum(t.fare for t in tickets)` reads an attribute from every object.
            """,
        ),
    ],
    [
        mcq(
            "What is the purpose of the `__init__` method?",
            [
                "To set up a new object's attributes when it's created",
                "To delete an object",
                "To print an object",
                "To import a class",
            ],
            "To set up a new object's attributes when it's created",
            "Python calls `__init__` automatically right after creating an object, so it's where the starting attributes are stored on `self`.",
        ),
        mcq(
            "In `acc.deposit(500)`, what does `self` refer to inside `deposit`?",
            ["acc", "500", "the BankAccount class", "nothing"],
            "acc",
            "Python passes the object before the dot as the first argument, so `self` is `acc` and `amount` is 500.",
        ),
        mcq(
            "A variable defined directly inside the class body (not on `self`) is a...",
            ["class attribute shared by all objects", "local variable", "instance attribute", "method"],
            "class attribute shared by all objects",
            "Names assigned in the class body belong to the class itself, so every object sees the same value.",
        ),
        mcq(
            "Which line correctly creates an object of `class Student:` whose `__init__(self, name)` takes a name?",
            ['s = Student("Asha")', 's = Student(self, "Asha")', 's = new Student("Asha")', 's = Student.__init__("Asha")'],
            's = Student("Asha")',
            "You call the class like a function and pass only the real arguments. Python creates the object and supplies `self` itself.",
        ),
        out(
            "What is printed?",
            '''
            class Counter:
                def __init__(self):
                    self.count = 0
                def add(self):
                    self.count += 1

            c = Counter()
            c.add(); c.add(); c.add()
            print(c.count)
            ''',
            "`count` starts at 0 in `__init__`, and each call to `add()` increases this object's count by one, giving 3.",
        ),
        out(
            "What is the output?",
            '''
            class Shop:
                city = "Pune"
                def __init__(self, name):
                    self.name = name

            a = Shop("Chai Point")
            b = Shop("Vada House")
            Shop.city = "Nashik"
            print(a.name, a.city, b.city)
            ''',
            "`city` is a class attribute shared by both shops, so changing `Shop.city` changes it for both. Each shop keeps its own `name`.",
        ),
        out(
            "What does this print?",
            '''
            class Box:
                def __init__(self, items):
                    self.items = items
                def size(self):
                    return len(self.items)

            boxes = [Box([1, 2]), Box([]), Box([5, 6, 7])]
            print([b.size() for b in boxes])
            ''',
            "Each `Box` object has its own `items` list. The comprehension calls `size()` on each object: 2, 0 and 3.",
        ),
        fill(
            "Fill in the method name Python calls automatically when an object is created.",
            '''
            class Book:
                def ____(self, title):
                    self.title = title

            print(Book("Godaan").title)
            ''',
            "__init__",
            "`__init__` is the initialiser. It receives the new object as `self` and stores `title` on it.",
        ),
        fill(
            "Fill in the blank so the method updates this object's balance.",
            '''
            class Wallet:
                def __init__(self):
                    self.balance = 0
                def add(self, amount):
                    ____.balance += amount

            w = Wallet()
            w.add(100)
            print(w.balance)
            ''',
            "self",
            "Inside a method, `self` is the current object, so `self.balance` refers to this wallet's balance.",
        ),
        fill(
            "Fill in the keyword that starts a class definition.",
            '''
            ____ Student:
                pass

            print(type(Student()).__name__)
            ''',
            "class",
            "The `class` keyword defines a new type. Even an empty class (with `pass`) can create objects.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between a class and an object?",
            """
            A **class** is a blueprint that defines what data and behaviour its objects will have. An **object** (or instance) is a concrete thing built from that blueprint, with its own data.

            ```python
            class Car:
                def __init__(self, model):
                    self.model = model

            a = Car("Nexon")    # object 1
            b = Car("Creta")    # object 2
            ```

            One class, many objects: just as the design of a house is used to build many houses.

            💡 Interview tip: the blueprint-and-house analogy is short and always lands well.
            """,
        ),
        iv(
            "basic",
            "What is `self` in Python?",
            """
            `self` is the first parameter of an instance method and refers to **the object the method was called on**. `acc.deposit(500)` is effectively `BankAccount.deposit(acc, 500)`. Through `self`, a method reads and changes that object's attributes (`self.balance`).

            `self` isn't a keyword; it's a strong convention. Python passes it automatically, so you never write it in the call.

            💡 Interview tip: showing the `ClassName.method(obj, ...)` equivalence proves you understand what `self` really is.
            """,
        ),
        iv(
            "basic",
            "What is `__init__`? Is it a constructor?",
            """
            `__init__` is the **initialiser**: Python calls it automatically after creating a new object, to set its starting attributes. It's commonly called a constructor, but strictly speaking the object is created first by `__new__`, and `__init__` only fills it in. `__init__` must return `None`.

            ```python
            class Point:
                def __init__(self, x, y):
                    self.x, self.y = x, y
            ```

            💡 Interview tip: mentioning `__new__` vs `__init__` turns a basic answer into an impressive one.
            """,
        ),
        iv(
            "basic",
            "What are the four pillars of OOP?",
            """
            1. **Encapsulation**: bundling data and methods together, and controlling access to the data.
            2. **Abstraction**: exposing what an object does while hiding how it does it.
            3. **Inheritance**: building new classes from existing ones to reuse code.
            4. **Polymorphism**: one interface, many forms; the same method name behaves differently in different classes.

            Python supports all four, though it relies on conventions (such as `_name` for internal attributes) rather than strict access modifiers.

            💡 Interview tip: give a one-line real example for each pillar, such as a bank account for encapsulation.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between class attributes and instance attributes?",
            """
            **Instance attributes** are set on `self` and are unique to each object. **Class attributes** are defined in the class body and shared by all instances.

            ```python
            class Account:
                bank = "PyLearn Bank"        # class attribute
                def __init__(self, bal):
                    self.balance = bal       # instance attribute
            ```

            Attribute lookup checks the instance first, then the class. Assigning through an instance (`a.bank = "X"`) creates an instance attribute that hides the class one. Watch out for mutable class attributes like lists, which all instances share.

            💡 Interview tip: mention the shared-list bug; it's the most common real mistake with class attributes.
            """,
        ),
        iv(
            "intermediate",
            "How does Python handle private attributes?",
            """
            Python has no truly private attributes. It uses **conventions**:

            - `_balance` (one underscore): "internal, please don't touch". Nothing enforces it.
            - `__balance` (two underscores): **name mangling**. Python renames it to `_BankAccount__balance`, which prevents accidental clashes in subclasses.

            For controlled access, use **properties**:

            ```python
            @property
            def balance(self):
                return self._balance
            ```

            💡 Interview tip: say "we're all consenting adults here"; it's the Python philosophy behind these conventions.
            """,
        ),
        iv(
            "intermediate",
            "What is `__dict__` on an object?",
            """
            Most objects store their instance attributes in a dictionary called `__dict__`:

            ```python
            acc = BankAccount("Asha", 500)
            acc.__dict__   # {'holder': 'Asha', 'balance': 500}
            ```

            Class attributes live in the class's own `__dict__`. This is why you can add attributes to an object at any time (`acc.nickname = "A"`). `vars(acc)` returns the same dictionary, and it's handy for debugging or converting an object to JSON.

            💡 Interview tip: mention `__slots__` as the way to remove `__dict__` and save memory; it's a natural follow-up.
            """,
        ),
        iv(
            "intermediate",
            "What are instance methods, class methods and static methods?",
            """
            - **Instance method**: takes `self` and works with one object's data.
            - **Class method** (`@classmethod`): takes `cls`, works with the class itself; often used as an alternative constructor.
            - **Static method** (`@staticmethod`): takes neither; a utility function that just lives inside the class.

            ```python
            class Date:
                @classmethod
                def from_string(cls, s):
                    d, m, y = map(int, s.split("-"))
                    return cls(d, m, y)
            ```

            💡 Interview tip: the "alternative constructor" use of `@classmethod` is the example interviewers expect.
            """,
        ),
        iv(
            "advanced",
            "What is `__slots__` and when would you use it?",
            """
            By default every object has a `__dict__`, which costs memory. Declaring `__slots__` fixes the set of allowed attributes and stores them in a compact array instead:

            ```python
            class Point:
                __slots__ = ("x", "y")
                def __init__(self, x, y):
                    self.x, self.y = x, y
            ```

            Benefits: much less memory per object and slightly faster attribute access, useful when you create millions of small objects. Trade-offs: you can't add new attributes, and it complicates multiple inheritance.

            💡 Interview tip: mention `@dataclass(slots=True)` (3.10+); it gives you slots with almost no extra code.
            """,
        ),
        iv(
            "advanced",
            "What are dataclasses and why use them?",
            """
            `@dataclass` (Python 3.7+) automatically writes `__init__`, `__repr__` and `__eq__` for classes that mainly hold data:

            ```python
            from dataclasses import dataclass

            @dataclass
            class Student:
                name: str
                marks: int = 0

            Student("Asha", 90)   # Student(name='Asha', marks=90)
            ```

            Options include `frozen=True` (immutable and hashable), `order=True` (comparison operators) and `slots=True`. They remove boilerplate and reduce bugs in record-style classes.

            💡 Interview tip: say you'd reach for a dataclass before writing `__init__` by hand for a data record.
            """,
        ),
    ],
    [
        prob(
            "class-rectangle",
            "Rectangle class",
            "easy",
            """
            Complete the class `Rectangle` with an `__init__(self, length, width)` and a method `area()`. Then write a function `rectangle_area(length, width)` that creates a `Rectangle` and returns its area.

            **Example:** `rectangle_area(5, 3)` returns `15`.
            """,
            "rectangle_area",
            '''
            class Rectangle:
                def __init__(self, length, width):
                    """Store the length and width."""
                    pass

                def area(self):
                    """Return length x width."""
                    return 0


            def rectangle_area(length, width):
                """Create a Rectangle and return its area."""
                return Rectangle(length, width).area()
            ''',
            [
                ("(5, 3)", "15"),
                ("(2.5, 4)", "10.0"),
                ("(0, 9)", "0"),
                ("(1, 1)", "1"),
                ("(1000, 2000)", "2000000"),
            ],
            [
                "In `__init__`, store both values on `self`: `self.length = length`.",
                "`area()` returns `self.length * self.width`.",
            ],
            '''
            class Rectangle:
                def __init__(self, length, width):
                    """Store the length and width."""
                    self.length = length
                    self.width = width

                def area(self):
                    """Return length x width."""
                    return self.length * self.width


            def rectangle_area(length, width):
                """Create a Rectangle and return its area."""
                return Rectangle(length, width).area()
            ''',
        ),
        prob(
            "class-bank-transactions",
            "Bank account transactions",
            "medium",
            """
            Complete `BankAccount` with `deposit(amount)` and `withdraw(amount)`. A withdrawal larger than the balance must be **ignored**. Then `final_balance(opening, transactions)` creates an account and applies each transaction: positive numbers are deposits and negative numbers are withdrawals. Return the final balance.

            **Example:** `final_balance(1000, [500, -200, -5000, 100])` returns `1400` (the -5000 is ignored).
            """,
            "final_balance",
            '''
            class BankAccount:
                def __init__(self, balance):
                    self.balance = balance

                def deposit(self, amount):
                    """Add amount to the balance."""
                    pass

                def withdraw(self, amount):
                    """Subtract amount if there is enough balance; otherwise ignore it."""
                    pass


            def final_balance(opening, transactions):
                """Apply deposits (+) and withdrawals (-) and return the balance."""
                account = BankAccount(opening)
                for t in transactions:
                    if t >= 0:
                        account.deposit(t)
                    else:
                        account.withdraw(-t)
                return account.balance
            ''',
            [
                ("(1000, [500, -200, -5000, 100])", "1400"),
                ("(0, [100, -100])", "0"),
                ("(500, [])", "500"),
                ("(50, [-60, -50])", "0"),
                ("(100, [-30, 20, -200, -90])", "0"),
            ],
            [
                "`deposit` is one line: `self.balance += amount`.",
                "In `withdraw`, only subtract when `amount <= self.balance`.",
            ],
            '''
            class BankAccount:
                def __init__(self, balance):
                    self.balance = balance

                def deposit(self, amount):
                    """Add amount to the balance."""
                    self.balance += amount

                def withdraw(self, amount):
                    """Subtract amount if there is enough balance; otherwise ignore it."""
                    if amount <= self.balance:      # protect against overdraft
                        self.balance -= amount


            def final_balance(opening, transactions):
                """Apply deposits (+) and withdrawals (-) and return the balance."""
                account = BankAccount(opening)
                for t in transactions:
                    if t >= 0:
                        account.deposit(t)
                    else:
                        account.withdraw(-t)
                return account.balance
            ''',
        ),
        prob(
            "class-library-books",
            "Library with a shared counter",
            "hard",
            """
            Complete the class `Book` so that:

            - each book stores `title` and `available` (`True` at the start),
            - a **class attribute** `issued_count` counts how many books are currently issued across **all** books,
            - `issue()` marks the book unavailable and increases `issued_count`, but only if it was available,
            - `return_book()` does the reverse, but only if it was issued.

            `library_report(actions)` resets the counter, creates the books and applies actions like `("issue", "Godaan")`. It returns `(issued_count, sorted list of available titles)`.

            **Example:** `library_report([("issue", "A"), ("issue", "A"), ("issue", "B")])` returns `(2, ["C"])` for a library holding A, B and C (A is issued only once, then B).
            """,
            "library_report",
            '''
            class Book:
                issued_count = 0   # shared by all books

                def __init__(self, title):
                    self.title = title
                    self.available = True

                def issue(self):
                    """Issue the book if it is available."""
                    pass

                def return_book(self):
                    """Return the book if it was issued."""
                    pass


            def library_report(actions, titles=("A", "B", "C")):
                """Apply (action, title) pairs and return (issued_count, available titles)."""
                Book.issued_count = 0
                books = {t: Book(t) for t in titles}
                for action, title in actions:
                    if action == "issue":
                        books[title].issue()
                    else:
                        books[title].return_book()
                available = sorted(t for t, b in books.items() if b.available)
                return Book.issued_count, available
            ''',
            [
                ("([('issue', 'A'), ('issue', 'A'), ('issue', 'B')],)", "(2, ['C'])"),
                ("([],)", "(0, ['A', 'B', 'C'])"),
                ("([('return', 'A')],)", "(0, ['A', 'B', 'C'])"),
                ("([('issue', 'A'), ('return', 'A'), ('issue', 'C')],)", "(1, ['A', 'B'])"),
                ("([('issue', 'A'), ('issue', 'B'), ('issue', 'C'), ('return', 'B'), ('return', 'B')],)", "(2, ['B'])"),
            ],
            [
                "Change the shared counter through the class: `Book.issued_count += 1`, not `self.issued_count += 1`.",
                "Check `self.available` before changing anything, so issuing twice or returning twice has no effect.",
            ],
            '''
            class Book:
                issued_count = 0   # shared by all books

                def __init__(self, title):
                    self.title = title
                    self.available = True

                def issue(self):
                    """Issue the book if it is available."""
                    if self.available:
                        self.available = False
                        Book.issued_count += 1    # update the shared counter on the class

                def return_book(self):
                    """Return the book if it was issued."""
                    if not self.available:
                        self.available = True
                        Book.issued_count -= 1


            def library_report(actions, titles=("A", "B", "C")):
                """Apply (action, title) pairs and return (issued_count, available titles)."""
                Book.issued_count = 0
                books = {t: Book(t) for t in titles}
                for action, title in actions:
                    if action == "issue":
                        books[title].issue()
                    else:
                        books[title].return_book()
                available = sorted(t for t, b in books.items() if b.available)
                return Book.issued_count, available
            ''',
        ),
    ],
    [
        "Getting 'takes 1 positional argument but 2 were given'? Ask me to check for a missing `self`.",
        "Not sure whether a value should be a class or instance attribute? Describe it and I'll hint.",
        "Ask me to help you turn a group of related variables into a class, one step at a time.",
        "Attribute not changing? Show me your method and I'll point you toward `self`.",
    ],
)
