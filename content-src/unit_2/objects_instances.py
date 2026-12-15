"""Unit II, topic 12: Objects as instances of classes."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    2,
    theory(
        """
        A class is only a blueprint; the real work is done by **objects** (also called **instances**) created from it. Each object carries its own data, so a hundred `Student` objects can hold a hundred different names and marks. In this topic you'll create objects, see how `self` keeps them apart, and teach your objects to describe themselves with `__str__` and `__repr__`.
        """,
        [
            sec(
                "Creating objects",
                """
                You create an object by **calling the class**: `s = Student("Asha", [88, 92])`. This is called **instantiation**. Python:

                1. creates a new, empty object,
                2. calls `__init__` with that object as `self` and your arguments,
                3. returns the object, which you store in a variable.

                Every call creates a **brand-new, separate** object, even with identical arguments. Objects can be created anywhere: in a loop, inside a function, or from data such as rows in a file. Storing them in a list (`students = [Student(n, m) for n, m in data]`) lets you process many records with one loop.
                """,
                """
                class Student:
                    def __init__(self, name, marks):
                        self.name = name
                        self.marks = marks

                s1 = Student("Asha", [88, 92])
                s2 = Student("Ravi", [75, 81])
                """,
            ),
            sec(
                "self and independent state",
                """
                When you call `s1.average()`, Python runs `Student.average(s1)`. Inside the method, `self` **is** `s1`, so `self.marks` means "s1's marks". Call `s2.average()` and `self` becomes `s2`.

                That is how one method serves every object while each object keeps its **own state**. Changing `s1.marks` has no effect on `s2`, because they are separate objects with separate attributes.

                You can even see the equivalence yourself: `Student.average(s1)` gives exactly the same result as `s1.average()`. The dot syntax is just a convenient shortcut that passes the object for you.
                """,
                """
                class Student:
                    def __init__(self, name, marks):
                        self.name, self.marks = name, marks
                    def average(self):
                        return sum(self.marks) / len(self.marks)

                s1.average() == Student.average(s1)   # True
                """,
            ),
            sec(
                "__str__ and __repr__",
                """
                Printing an object normally shows something unhelpful like `<__main__.Student object at 0x7f...>`. Two special methods fix that:

                - `__str__(self)` returns a **friendly, readable** description for users. `print(obj)` and `str(obj)` use it.
                - `__repr__(self)` returns an **unambiguous, developer-facing** description, ideally code that could recreate the object: `Student('Asha', [88, 92])`. The REPL, debuggers and containers like lists use it.

                If you define only `__repr__`, Python uses it for `str()` too, so `__repr__` is the one to write first. Both must **return** a string, not print it. In f-strings, `{obj}` uses `__str__` and `{obj!r}` uses `__repr__`.
                """,
                """
                class Student:
                    def __init__(self, name, marks):
                        self.name, self.marks = name, marks
                    def __str__(self):
                        return f"{self.name} ({len(self.marks)} subjects)"
                    def __repr__(self):
                        return f"Student({self.name!r}, {self.marks!r})"
                """,
            ),
            sec(
                "Identity: id(), is and ==",
                """
                Every object has an **identity**, a unique number for its lifetime, which `id(obj)` returns (in CPython it's the memory address).

                - `a is b` is `True` when both names refer to the **same object** (`id(a) == id(b)`).
                - `a == b` compares **values**. For your own classes, `==` falls back to identity unless you define `__eq__`.

                Assigning `b = a` doesn't copy; it gives the same object a second name, so a change made through `b` is visible through `a`. Two separately created objects with identical data are **different** objects: `is` is `False`, and `==` is also `False` until you write an `__eq__` method that compares their attributes.
                """,
                """
                a = Student("Asha", [90])
                b = a                       # same object
                c = Student("Asha", [90])   # a different object
                a is b, a is c              # (True, False)
                id(a) == id(b)              # True
                """,
            ),
            sec(
                "isinstance() and type()",
                """
                `type(obj)` returns the exact class of an object, and `isinstance(obj, Class)` checks whether an object is an instance of a class **or of any of its subclasses**. You can also pass a tuple: `isinstance(x, (int, float))`.

                Prefer `isinstance()` over `type(obj) == Class`, because it works correctly with inheritance (next topic): a `Car` that inherits from `Vehicle` *is* a vehicle.

                `isinstance()` is useful for validating inputs (`if not isinstance(marks, list): raise TypeError(...)`) and for handling mixed collections. Overusing it is a hint that **polymorphism** (giving each class its own version of a method) would be cleaner.
                """,
                """
                s = Student("Asha", [90])
                type(s) is Student              # True
                isinstance(s, Student)          # True
                isinstance(5, (int, float))     # True
                isinstance("5", int)            # False
                """,
            ),
        ],
        [
            "Calling a class creates a new, separate object (an instance) and runs `__init__`.",
            "`obj.method()` is shorthand for `Class.method(obj)`; `self` is that object.",
            "Each object keeps its own attribute values (independent state).",
            "`__str__` gives a friendly text for `print()`; `__repr__` gives an unambiguous developer view.",
            "`id()` gives an object's identity; `is` compares identity and `==` compares values.",
            "`b = a` makes a second name for the same object, not a copy.",
            "Use `isinstance()` rather than `type() ==` because it respects inheritance.",
        ],
        [
            "Printing inside `__str__` instead of returning a string, which raises `TypeError`.",
            "Assuming two objects with the same data are `==` without defining `__eq__`.",
            "Expecting `b = a` to copy an object; both names now point to one object.",
            "Comparing types with `type(x) == Parent`, which fails for subclasses; use `isinstance`.",
        ],
    ),
    [
        ex(
            "Many students, independent state",
            '''
            class Student:
                def __init__(self, name, marks):
                    self.name = name
                    self.marks = marks

                def average(self):
                    return round(sum(self.marks) / len(self.marks), 2)

            asha = Student("Asha", [88, 92, 79])
            ravi = Student("Ravi", [65, 70, 72])

            asha.marks.append(95)              # changes only Asha
            print(asha.name, asha.marks, asha.average())
            print(ravi.name, ravi.marks, ravi.average())
            print("Same as Student.average(ravi)?", Student.average(ravi) == ravi.average())
            ''',
            """
            `asha` and `ravi` are two objects made from the same class, each with its own `marks` list. Appending to Asha's marks doesn't touch Ravi's. The last line shows that `ravi.average()` is just a shortcut for `Student.average(ravi)`; that's where `self` comes from.
            """,
        ),
        ex(
            "__str__ and __repr__",
            '''
            class Student:
                def __init__(self, name, marks):
                    self.name = name
                    self.marks = marks

                def __str__(self):
                    return f"{self.name} - average {sum(self.marks) / len(self.marks):.1f}"

                def __repr__(self):
                    return f"Student({self.name!r}, {self.marks!r})"

            s = Student("Meena", [90, 85, 95])
            print(s)                 # uses __str__
            print(repr(s))           # uses __repr__
            print([s])               # lists show their items with __repr__
            print(f"Topper: {s} | debug: {s!r}")
            ''',
            """
            `print(s)` calls `__str__`, which gives a friendly summary. `repr(s)` and the list display use `__repr__`, which looks like the code that would recreate the object. In f-strings, `{s}` uses `__str__` and `{s!r}` uses `__repr__`.
            """,
        ),
        ex(
            "Identity: is, == and id()",
            '''
            class Point:
                def __init__(self, x, y):
                    self.x = x
                    self.y = y

            p1 = Point(2, 3)
            p2 = p1                 # second name for the same object
            p3 = Point(2, 3)        # separate object, same data

            p2.x = 10
            print("p1.x after changing p2.x:", p1.x)
            print("p1 is p2:", p1 is p2, "| same id:", id(p1) == id(p2))
            print("p1 is p3:", p1 is p3)
            print("p1 == p3:", p1 == p3, "(no __eq__, so == compares identity)")
            ''',
            """
            `p2 = p1` doesn't copy the point; both names refer to one object, so changing `p2.x` also changes what `p1.x` shows. `p3` is a separate object with the same starting data, so `is` is False. Without an `__eq__` method, `==` falls back to identity and is also False.
            """,
        ),
        ex(
            "isinstance() for safe processing",
            '''
            class Student:
                def __init__(self, name, marks):
                    self.name = name
                    self.marks = marks

            records = [Student("Asha", [91, 88]), "not a student", 42, Student("Kabir", [55, 61])]

            for item in records:
                if isinstance(item, Student):
                    print(f"{item.name}: best mark {max(item.marks)}")
                else:
                    print(f"Skipping {item!r} ({type(item).__name__})")

            print(isinstance(3.5, (int, float)), isinstance("3.5", (int, float)))
            ''',
            """
            The list mixes `Student` objects with other values. `isinstance(item, Student)` lets us handle students and safely skip everything else, using `type(item).__name__` to report what was skipped. Passing a tuple of types checks against several types at once.
            """,
        ),
    ],
    [
        mcq(
            "What does `print(obj)` call to get the text it shows?",
            ["__str__ (falling back to __repr__)", "__init__", "__print__", "__name__"],
            "__str__ (falling back to __repr__)",
            "`print()` uses `str(obj)`, which calls `__str__`. If it's missing, Python uses `__repr__`.",
        ),
        mcq(
            "After `a = Student(\"Asha\")` and `b = a`, which is true?",
            ["a is b is True", "b is a copy of a", "a == b is False", "b is None"],
            "a is b is True",
            "Assignment never copies an object. `b` is a second name for the same object, so `a is b` is True.",
        ),
        mcq(
            "Why is `isinstance(obj, Vehicle)` preferred over `type(obj) == Vehicle`?",
            ["It also accepts subclasses of Vehicle", "It is shorter to type", "type() doesn't work on objects", "It changes the object's type"],
            "It also accepts subclasses of Vehicle",
            "`isinstance` respects inheritance, so a `Car(Vehicle)` object passes. `type(obj) == Vehicle` fails for subclasses.",
        ),
        mcq(
            "Which method should return code-like text such as `Point(2, 3)`?",
            ["__repr__", "__str__", "__init__", "__eq__"],
            "__repr__",
            "`__repr__` is the unambiguous, developer-facing representation, ideally one that could recreate the object.",
        ),
        out(
            "What is printed?",
            '''
            class Pen:
                def __init__(self, color):
                    self.color = color
                def __str__(self):
                    return f"{self.color} pen"

            print(Pen("blue"), str(Pen("red")).upper())
            ''',
            "`print` uses `__str__` for the first pen. `str()` also calls `__str__`, and `.upper()` capitalises the result.",
        ),
        out(
            "What is the output?",
            '''
            class Score:
                def __init__(self, runs):
                    self.runs = runs

            a = Score(50)
            b = a
            b.runs += 25
            print(a.runs, a is b)
            ''',
            "`b` refers to the same object as `a`, so adding 25 through `b` changes the object both names share.",
        ),
        out(
            "What does this print?",
            '''
            class Item:
                def __init__(self, name):
                    self.name = name
                def __repr__(self):
                    return f"Item({self.name!r})"

            print([Item("tea"), Item("rusk")])
            ''',
            "A list displays its items using `__repr__`, so each item shows as `Item('...')`.",
        ),
        fill(
            "Fill in the special method that `print()` uses for a friendly description.",
            '''
            class City:
                def __init__(self, name):
                    self.name = name
                def ____(self):
                    return f"City of {self.name}"

            print(City("Jaipur"))
            ''',
            "__str__",
            "`__str__` returns the human-friendly text that `print()` and `str()` show.",
        ),
        fill(
            "Fill in the operator that checks whether two names refer to the same object.",
            '''
            class Box:
                pass

            a = Box()
            b = a
            print(a ____ b)
            ''',
            "is",
            "`is` compares identity. Since `b = a` didn't create a new object, `a is b` is True.",
        ),
        fill(
            "Fill in the built-in that checks whether `s` is a `Student`.",
            '''
            class Student:
                pass

            s = Student()
            print(____(s, Student))
            ''',
            "isinstance",
            "`isinstance(obj, Class)` returns True when obj is an instance of that class or one of its subclasses.",
        ),
    ],
    [
        iv(
            "basic",
            "What is an instance in Python?",
            """
            An **instance** is an individual object created from a class. Calling the class (`Student("Asha")`) creates a new instance, runs `__init__` and returns it. Each instance has its own attributes (state) but shares the class's methods.

            ```python
            a = Student("Asha")
            b = Student("Ravi")
            isinstance(a, Student)   # True
            ```

            "Object" and "instance" are often used interchangeably; "instance of X" emphasises which class it came from.

            💡 Interview tip: mention that methods live on the class while data lives on the instance; it shows you know where things are stored.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `__str__` and `__repr__`?",
            """
            - `__str__`: readable text for **end users**, used by `print()` and `str()`.
            - `__repr__`: unambiguous text for **developers**, used by the REPL, `repr()`, debuggers and containers. Ideally it looks like code that recreates the object.

            ```python
            def __repr__(self):
                return f"Point({self.x}, {self.y})"
            ```

            If only `__repr__` is defined, `str()` falls back to it, so always write `__repr__` first.

            💡 Interview tip: say "repr is for developers, str is for users" in one sentence, then give the fallback rule.
            """,
        ),
        iv(
            "basic",
            "Can objects of the same class have different attribute values?",
            """
            Yes. That's the point of instances. Each object stores its own attributes, usually set in `__init__`, so `Student("Asha", 90)` and `Student("Ravi", 75)` hold different names and marks. Changing one object's attributes never affects another object, unless they share a mutable value, such as a list passed to both, or a mutable class attribute.

            💡 Interview tip: mention the shared-mutable exception; it shows you understand where bugs come from.
            """,
        ),
        iv(
            "basic",
            "What does `id()` return?",
            """
            `id(obj)` returns an integer that uniquely identifies an object **during its lifetime**. In CPython it's the object's memory address. Two objects that exist at the same time never share an id, but an id can be reused after an object is garbage-collected.

            ```python
            a = [1]; b = a
            id(a) == id(b)   # True: same object
            ```

            `a is b` is equivalent to `id(a) == id(b)`.

            💡 Interview tip: add "ids can be reused after an object is freed"; it's a detail most people miss.
            """,
        ),
        iv(
            "intermediate",
            "How do you make two objects compare equal with `==`?",
            """
            Define `__eq__`. By default `==` on custom objects compares identity, so two objects with the same data are not equal:

            ```python
            class Point:
                def __init__(self, x, y):
                    self.x, self.y = x, y
                def __eq__(self, other):
                    if not isinstance(other, Point):
                        return NotImplemented
                    return (self.x, self.y) == (other.x, other.y)
            ```

            Returning `NotImplemented` for other types lets Python try the reverse comparison. Defining `__eq__` sets `__hash__` to `None`, so define `__hash__` too if objects must work in sets or as dict keys.

            💡 Interview tip: the `__hash__` side effect is the detail interviewers are fishing for.
            """,
        ),
        iv(
            "intermediate",
            "How do you copy an object?",
            """
            Assignment (`b = a`) never copies. Use the `copy` module:

            - `copy.copy(obj)`: **shallow copy**, a new object whose attributes refer to the same inner objects.
            - `copy.deepcopy(obj)`: **deep copy**, which recursively copies the inner objects too.

            ```python
            import copy
            s2 = copy.deepcopy(s1)    # s2.marks is a separate list
            ```

            Classes can customise copying with `__copy__` and `__deepcopy__`. Dataclasses offer `dataclasses.replace(obj, field=new)` for a modified copy.

            💡 Interview tip: explain with a list attribute; showing the shared list in a shallow copy proves the difference.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `type()` and `isinstance()`?",
            """
            `type(obj)` returns the object's **exact** class. `isinstance(obj, cls)` returns `True` if obj is an instance of `cls` **or any subclass**, and accepts a tuple of classes.

            ```python
            class Vehicle: ...
            class Car(Vehicle): ...
            c = Car()
            type(c) == Vehicle       # False
            isinstance(c, Vehicle)   # True
            ```

            Prefer `isinstance` for checks, because it respects inheritance (the Liskov substitution principle). Use `type()` when you genuinely need the exact class.

            💡 Interview tip: naming the Liskov substitution principle is a nice senior-level touch.
            """,
        ),
        iv(
            "intermediate",
            "Can you add attributes to an object after it's created?",
            """
            Yes, for ordinary classes. Objects store attributes in a `__dict__`, so `s.nickname = "Ash"` simply adds a new entry, even if `__init__` never mentioned it. Other objects of the same class don't get it.

            This flexibility can hide typos (`s.markz = 90` silently creates a new attribute). To prevent it, use `__slots__` or a frozen dataclass, or keep all attributes defined in `__init__`.

            💡 Interview tip: mention the typo risk and `__slots__` as the guard; it shows production awareness.
            """,
        ),
        iv(
            "advanced",
            "How does Python destroy objects? What is `__del__`?",
            """
            CPython uses **reference counting**: each object tracks how many references point to it, and when the count drops to zero it is freed immediately. A separate **cyclic garbage collector** cleans up groups of objects that refer to each other.

            `__del__` is a finaliser called just before an object is destroyed, but its timing isn't guaranteed (especially with cycles or at interpreter exit), and exceptions inside it are ignored. For cleanup such as closing files, use a `with` statement (context manager) instead.

            💡 Interview tip: say "don't rely on `__del__`, use context managers"; it's the practical answer they want.
            """,
        ),
        iv(
            "advanced",
            "What is the difference between `__new__` and `__init__`?",
            """
            Creating an object happens in two steps:

            1. `__new__(cls, ...)` is a static method that **creates and returns** the new instance.
            2. `__init__(self, ...)` **initialises** that instance and must return `None`.

            You rarely override `__new__`. Typical reasons: subclassing immutable types like `int`, `str` or `tuple` (their value must be set at creation), implementing singletons, or caching instances.

            ```python
            class Upper(str):
                def __new__(cls, text):
                    return super().__new__(cls, text.upper())
            ```

            💡 Interview tip: the immutable-subclass example shows you know *why* `__new__` exists.
            """,
        ),
    ],
    [
        prob(
            "obj-student-average",
            "Student average",
            "easy",
            """
            Complete the `Student` class: `__init__(self, name, marks)` stores both, and `average()` returns the average of `marks` rounded to 2 places (0 if there are no marks). `student_average(name, marks)` creates a student and returns the average.

            **Example:** `student_average("Asha", [80, 90, 85])` returns `85.0`.
            """,
            "student_average",
            '''
            class Student:
                def __init__(self, name, marks):
                    """Store the name and the list of marks."""
                    self.name = name

                def average(self):
                    """Return the average mark rounded to 2 places, or 0."""
                    return 0


            def student_average(name, marks):
                """Create a Student and return its average."""
                return Student(name, marks).average()
            ''',
            [
                ('("Asha", [80, 90, 85])', "85.0"),
                ('("Ravi", [70, 71])', "70.5"),
                ('("Nobody", [])', "0"),
                ('("Kabir", [33])', "33.0"),
                ('("Zoya", [99, 98, 97, 96])', "97.5"),
            ],
            [
                "Store the marks too: `self.marks = marks`.",
                "In `average`, return 0 when `self.marks` is empty, otherwise `round(sum(...) / len(...), 2)`.",
            ],
            '''
            class Student:
                def __init__(self, name, marks):
                    """Store the name and the list of marks."""
                    self.name = name
                    self.marks = marks

                def average(self):
                    """Return the average mark rounded to 2 places, or 0."""
                    if not self.marks:
                        return 0
                    return round(sum(self.marks) / len(self.marks), 2)


            def student_average(name, marks):
                """Create a Student and return its average."""
                return Student(name, marks).average()
            ''',
        ),
        prob(
            "obj-point-repr",
            "Readable points",
            "medium",
            """
            Complete the `Point` class so that `str(p)` gives `"(x, y)"` and `repr(p)` gives `"Point(x=<x>, y=<y>)"`. `describe_point(x, y)` returns a tuple `(str(p), repr(p))`.

            **Example:** `describe_point(2, 3)` returns `("(2, 3)", "Point(x=2, y=3)")`.
            """,
            "describe_point",
            '''
            class Point:
                def __init__(self, x, y):
                    self.x = x
                    self.y = y

                def __str__(self):
                    """Return '(x, y)'."""
                    return ""

                def __repr__(self):
                    """Return 'Point(x=..., y=...)'."""
                    return ""


            def describe_point(x, y):
                """Return (str(point), repr(point))."""
                p = Point(x, y)
                return str(p), repr(p)
            ''',
            [
                ("(2, 3)", "('(2, 3)', 'Point(x=2, y=3)')"),
                ("(0, -1)", "('(0, -1)', 'Point(x=0, y=-1)')"),
                ("(0, 0)", "('(0, 0)', 'Point(x=0, y=0)')"),
                ("(1.5, 2.25)", "('(1.5, 2.25)', 'Point(x=1.5, y=2.25)')"),
                ("(-100, 100)", "('(-100, 100)', 'Point(x=-100, y=100)')"),
            ],
            [
                "Both methods must **return** an f-string, such as `f\"({self.x}, {self.y})\"`.",
                "For `__repr__`, include the class name and the field names: `f\"Point(x={self.x}, y={self.y})\"`.",
            ],
            '''
            class Point:
                def __init__(self, x, y):
                    self.x = x
                    self.y = y

                def __str__(self):
                    """Return '(x, y)'."""
                    return f"({self.x}, {self.y})"          # friendly form

                def __repr__(self):
                    """Return 'Point(x=..., y=...)'."""
                    return f"Point(x={self.x}, y={self.y})"  # developer form


            def describe_point(x, y):
                """Return (str(point), repr(point))."""
                p = Point(x, y)
                return str(p), repr(p)
            ''',
        ),
        prob(
            "obj-equal-students",
            "Equality by value",
            "hard",
            """
            Complete `Student.__eq__` so two students are equal when their `roll` numbers match (names can differ in spelling). Comparing a student with a non-student must be `False`. Also add `__hash__` so students can be stored in a set.

            `unique_rolls(records)` builds `Student` objects from `(roll, name)` pairs and returns how many **distinct** students there are, using a set.

            **Example:** `unique_rolls([(1, "Asha"), (2, "Ravi"), (1, "ASHA")])` returns `2`.
            """,
            "unique_rolls",
            '''
            class Student:
                def __init__(self, roll, name):
                    self.roll = roll
                    self.name = name

                def __eq__(self, other):
                    """Students are equal when their roll numbers match."""
                    return self is other

                def __hash__(self):
                    """Hash must agree with __eq__."""
                    return id(self)


            def unique_rolls(records):
                """Return the number of distinct students by roll number."""
                return len({Student(roll, name) for roll, name in records})
            ''',
            [
                ("([(1, 'Asha'), (2, 'Ravi'), (1, 'ASHA')],)", "2"),
                ("([(5, 'A'), (6, 'B')],)", "2"),
                ("([],)", "0"),
                ("([(7, 'X'), (7, 'Y'), (7, 'Z')],)", "1"),
                ("([(1, 'a'), (2, 'b'), (3, 'c'), (2, 'd'), (1, 'e')],)", "3"),
            ],
            [
                "In `__eq__`, return `False` if `other` isn't a `Student`, otherwise compare `self.roll == other.roll`.",
                "Objects that are equal must have equal hashes, so `__hash__` should return `hash(self.roll)`.",
            ],
            '''
            class Student:
                def __init__(self, roll, name):
                    self.roll = roll
                    self.name = name

                def __eq__(self, other):
                    """Students are equal when their roll numbers match."""
                    if not isinstance(other, Student):
                        return False
                    return self.roll == other.roll

                def __hash__(self):
                    """Hash must agree with __eq__."""
                    return hash(self.roll)    # equal rolls -> equal hashes


            def unique_rolls(records):
                """Return the number of distinct students by roll number."""
                return len({Student(roll, name) for roll, name in records})
            ''',
        ),
    ],
    [
        "Seeing `<__main__.X object at 0x...>`? Ask me how `__str__` or `__repr__` fixes it.",
        "Changed one object and another changed too? Ask me about `is`, `==` and aliasing.",
        "Not sure what `self` is in your method? Show me the call and I'll trace it with you.",
        "Want objects that compare by value? I can hint at `__eq__` and `__hash__` step by step.",
    ],
)
