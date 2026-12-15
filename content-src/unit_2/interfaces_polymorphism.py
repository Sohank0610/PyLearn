"""Unit II, topic 15: Interfaces and polymorphism."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    2,
    theory(
        """
        **Polymorphism** means "many forms": the same operation works on different types, each in its own way. `len()` works on strings, lists and dictionaries; `+` adds numbers and joins strings. In this topic you'll make your own classes polymorphic with duck typing, define **interfaces** with abstract base classes, and teach operators like `+` and `len()` to work on your objects.
        """,
        [
            sec(
                "Polymorphism and duck typing",
                """
                Polymorphism lets one piece of code work with many types. If `Circle`, `Square` and `Triangle` all have an `area()` method, a single loop can handle all of them:

                `for s in shapes: print(s.area())`

                Python goes further with **duck typing**: "If it walks like a duck and quacks like a duck, it's a duck." Python doesn't check an object's class before calling a method; it only cares that the method **exists**. Classes don't need a common parent at all, as long as they provide the expected methods.

                This makes Python code flexible and short, but if an object lacks the method you get an `AttributeError` at run time. That's why tests matter, and why interfaces can help.
                """,
                """
                class Dog:
                    def speak(self): return "Woof"

                class Robot:                  # no common parent
                    def speak(self): return "Beep"

                for thing in [Dog(), Robot()]:
                    print(thing.speak())      # duck typing
                """,
            ),
            sec(
                "Interfaces with abc.ABC and @abstractmethod",
                """
                An **interface** is a promise: "every class of this kind provides these methods." Python expresses interfaces with **abstract base classes** from the `abc` module:

                - Inherit from `ABC`.
                - Mark required methods with `@abstractmethod` (they usually have no real body).

                You **can't create objects** of an abstract class, and a child class that forgets to implement an abstract method can't be instantiated either. The error appears as soon as you try to create the object (`TypeError: Can't instantiate abstract class ...`), long before the missing method would have been called. Abstract classes can still contain normal methods that children inherit, such as a `describe()` that uses `area()`.
                """,
                """
                from abc import ABC, abstractmethod

                class Shape(ABC):
                    @abstractmethod
                    def area(self):
                        ...

                    def describe(self):              # normal, inherited method
                        return f"Area = {self.area()}"
                """,
            ),
            sec(
                "Method overriding: one call, many behaviours",
                """
                The most common form of polymorphism is **overriding**: a parent defines a method, and each child provides its own version. Code that works with the parent type automatically uses the right version for each object:

                ```python
                def print_areas(shapes):
                    for s in shapes:
                        print(type(s).__name__, s.area())
                ```

                `print_areas` never checks which class it received. Add a new `Hexagon` class tomorrow and `print_areas` works without any change. This is the **open/closed principle**: open for extension, closed for modification.

                Without polymorphism you'd write long `if isinstance(s, Circle): ... elif isinstance(s, Square): ...` chains that must be edited every time a new class appears.
                """,
                """
                class Circle(Shape):
                    def __init__(self, r): self.r = r
                    def area(self): return round(3.14159 * self.r ** 2, 2)

                class Square(Shape):
                    def __init__(self, s): self.s = s
                    def area(self): return self.s * self.s
                """,
            ),
            sec(
                "Operator overloading",
                """
                Python's operators call **special (dunder) methods**. Defining them in your class makes the operators work on your objects:

                | Expression | Calls |
                |---|---|
                | `a + b` | `a.__add__(b)` |
                | `a - b`, `a * b` | `__sub__`, `__mul__` |
                | `a == b`, `a < b` | `__eq__`, `__lt__` |
                | `len(a)` | `a.__len__()` |
                | `str(a)` | `a.__str__()` |
                | `x in a` | `a.__contains__(x)` |

                A `Money` class with `__add__` lets you write `price + tax`, and a `Cart` with `__len__` works with `len(cart)`. `__add__` should **return a new object** rather than changing `self`. Return `NotImplemented` for types you don't support, so Python can try the other operand or raise a clear `TypeError`.
                """,
                """
                class Money:
                    def __init__(self, rupees): self.rupees = rupees
                    def __add__(self, other):
                        return Money(self.rupees + other.rupees)
                    def __str__(self):
                        return f"Rs {self.rupees}"

                print(Money(100) + Money(250))   # Rs 350
                """,
            ),
        ],
        [
            "Polymorphism: the same operation or method name works differently for different types.",
            "Duck typing: Python only cares that an object has the method, not what class it is.",
            "Abstract base classes (`ABC` + `@abstractmethod`) define interfaces.",
            "You can't instantiate an abstract class or a child that misses an abstract method.",
            "Overriding lets one loop handle many classes without `isinstance` chains.",
            "Operators call dunder methods: `+` → `__add__`, `len()` → `__len__`, `==` → `__eq__`.",
            "Operator methods should return new objects, and `NotImplemented` for unsupported types.",
        ],
        [
            "Forgetting to implement an abstract method, then getting `TypeError` when creating the object.",
            "Changing `self` inside `__add__` instead of returning a new object.",
            "Writing long `isinstance` chains instead of giving each class its own method.",
            "Returning a non-integer from `__len__`, which raises a `TypeError`.",
        ],
    ),
    [
        ex(
            "Duck typing: no common parent needed",
            '''
            class UPI:
                def pay(self, amount):
                    return f"Paid Rs {amount} via UPI"

            class Card:
                def pay(self, amount):
                    return f"Paid Rs {amount} by card (2% fee: Rs {amount * 0.02:.2f})"

            class Cash:
                def pay(self, amount):
                    return f"Collected Rs {amount} in cash"

            def checkout(method, amount):
                return method.pay(amount)        # works with anything that has pay()

            for m in [UPI(), Card(), Cash()]:
                print(checkout(m, 450))
            ''',
            """
            `UPI`, `Card` and `Cash` share no parent class, yet `checkout` works with all three because each has a `pay()` method. That's duck typing: Python calls the method without checking the type, and each class responds in its own way.
            """,
        ),
        ex(
            "Abstract base class as an interface",
            '''
            from abc import ABC, abstractmethod

            class Shape(ABC):
                @abstractmethod
                def area(self):
                    ...

                def describe(self):
                    return f"{type(self).__name__} with area {self.area()}"

            class Square(Shape):
                def __init__(self, side):
                    self.side = side
                def area(self):
                    return self.side ** 2

            class Incomplete(Shape):
                pass                              # forgot area()

            print(Square(4).describe())
            for cls in (Shape, Incomplete):
                try:
                    cls()
                except TypeError as err:
                    print("TypeError:", err)
            ''',
            """
            `Shape` declares `area()` as abstract, so `Square` must implement it, and then it inherits `describe()` for free. Creating a `Shape` or an `Incomplete` (which never wrote `area`) fails immediately with a `TypeError` that names the missing method, catching the mistake early.
            """,
        ),
        ex(
            "Polymorphism with Shape.area()",
            '''
            from abc import ABC, abstractmethod

            class Shape(ABC):
                @abstractmethod
                def area(self): ...

            class Circle(Shape):
                def __init__(self, r): self.r = r
                def area(self): return round(3.14159 * self.r ** 2, 2)

            class Rectangle(Shape):
                def __init__(self, w, h): self.w, self.h = w, h
                def area(self): return self.w * self.h

            class Triangle(Shape):
                def __init__(self, b, h): self.b, self.h = b, h
                def area(self): return 0.5 * self.b * self.h

            shapes = [Circle(3), Rectangle(4, 5), Triangle(6, 2)]
            for s in shapes:
                print(f"{type(s).__name__:<10} area = {s.area()}")
            print("Total area:", round(sum(s.area() for s in shapes), 2))
            ''',
            """
            The loop calls `s.area()` without knowing which shape it has; each class supplies its own formula. Adding a new shape means writing one new class, and the loop and the total stay exactly the same. That's polymorphism in action.
            """,
        ),
        ex(
            "Operator overloading: + and len()",
            '''
            class Money:
                def __init__(self, rupees):
                    self.rupees = rupees
                def __add__(self, other):
                    if not isinstance(other, Money):
                        return NotImplemented
                    return Money(self.rupees + other.rupees)
                def __str__(self):
                    return f"Rs {self.rupees:,}"

            class Cart:
                def __init__(self):
                    self.items = []
                def add(self, name, price):
                    self.items.append((name, Money(price)))
                def __len__(self):
                    return len(self.items)

            cart = Cart()
            cart.add("Kurta", 1299)
            cart.add("Dupatta", 499)
            total = cart.items[0][1] + cart.items[1][1]
            print("Items:", len(cart), "| Total:", total)
            ''',
            """
            `Money.__add__` makes `+` work between two `Money` objects and returns a **new** object. `Cart.__len__` makes the built-in `len()` work on a cart. `__str__` controls how the total prints, with a thousands separator.
            """,
        ),
    ],
    [
        mcq(
            "What does duck typing mean in Python?",
            [
                "An object is used if it has the needed methods, regardless of its class",
                "Every class must inherit from a Duck base class",
                "Types are checked before running the program",
                "Objects can change their class at run time",
            ],
            "An object is used if it has the needed methods, regardless of its class",
            "Python checks behaviour (does it have `speak()`?) rather than type, so unrelated classes can be used the same way.",
        ),
        mcq(
            "What happens when you try to create an object of a class with an unimplemented `@abstractmethod`?",
            ["TypeError", "The method returns None", "SyntaxError", "It works normally"],
            "TypeError",
            "Python refuses to instantiate a class that still has abstract methods, raising `TypeError: Can't instantiate abstract class`.",
        ),
        mcq(
            "Which special method does `a + b` call?",
            ["__add__", "__plus__", "__sum__", "__concat__"],
            "__add__",
            "`a + b` calls `a.__add__(b)`. If that returns `NotImplemented`, Python tries `b.__radd__(a)`.",
        ),
        mcq(
            "Which method makes `len(obj)` work on your class?",
            ["__len__", "__size__", "__count__", "__length__"],
            "__len__",
            "The built-in `len()` calls `obj.__len__()`, which must return a non-negative integer.",
        ),
        out(
            "What is printed?",
            '''
            class Cat:
                def sound(self): return "Meow"
            class Cow:
                def sound(self): return "Moo"

            print([a.sound() for a in [Cat(), Cow(), Cat()]])
            ''',
            "Each object uses its own `sound()` method, so the list collects the three results in order.",
        ),
        out(
            "What is the output?",
            '''
            class Vec:
                def __init__(self, x, y):
                    self.x, self.y = x, y
                def __add__(self, other):
                    return Vec(self.x + other.x, self.y + other.y)

            v = Vec(1, 2) + Vec(10, 20)
            print(v.x, v.y)
            ''',
            "`+` calls `__add__`, which returns a new `Vec` with the components added: (11, 22).",
        ),
        out(
            "What does this print?",
            '''
            class Playlist:
                def __init__(self, songs):
                    self.songs = songs
                def __len__(self):
                    return len(self.songs)

            p = Playlist(["Kesariya", "Tum Hi Ho"])
            print(len(p), bool(p), bool(Playlist([])))
            ''',
            "`len()` uses `__len__`. Without a `__bool__` method, Python also uses `__len__` for truthiness, so an empty playlist is False.",
        ),
        fill(
            "Fill in the decorator that marks `area` as a method every subclass must implement.",
            '''
            from abc import ABC, abstractmethod

            class Shape(ABC):
                @____
                def area(self):
                    ...

            print(Shape.__abstractmethods__)
            ''',
            "abstractmethod",
            "`@abstractmethod` adds `area` to the class's set of abstract methods, so subclasses must override it.",
        ),
        fill(
            "Fill in the method name so `==` compares two `Coin` objects by value.",
            '''
            class Coin:
                def __init__(self, value):
                    self.value = value
                def ____(self, other):
                    return self.value == other.value

            print(Coin(5) == Coin(5))
            ''',
            "__eq__",
            "`==` calls `__eq__`. Comparing the `value` attributes makes two different coin objects equal.",
        ),
        fill(
            "Fill in the base class needed to make `Payment` abstract.",
            '''
            from abc import ABC, abstractmethod

            class Payment(____):
                @abstractmethod
                def pay(self, amount):
                    ...

            print(Payment.__name__)
            ''',
            "ABC",
            "Abstract methods are only enforced on classes that inherit from `ABC` (or use `ABCMeta`).",
        ),
    ],
    [
        iv(
            "basic",
            "What is polymorphism? Give an example in Python.",
            """
            Polymorphism means the **same interface works with different types**, each behaving in its own way.

            ```python
            len("chai"), len([1, 2]), len({"a": 1})   # built-in polymorphism

            for s in [Circle(2), Square(3)]:
                print(s.area())                      # method overriding
            ```

            Python supports it through method overriding, duck typing and operator overloading (`+` adds numbers but joins strings).

            💡 Interview tip: give one built-in example and one user-defined example; it shows both understanding and practice.
            """,
        ),
        iv(
            "basic",
            "What is duck typing?",
            """
            Duck typing means an object's **suitability is decided by its methods and attributes**, not by its class: "if it walks like a duck and quacks like a duck, it's a duck".

            ```python
            def make_it_speak(x):
                return x.speak()   # any object with speak() works
            ```

            Classes don't need a common parent. File-like objects are a classic example: anything with `read()` and `write()` can stand in for a real file.

            💡 Interview tip: the file-like object example shows you've seen duck typing in real libraries.
            """,
        ),
        iv(
            "basic",
            "What is an abstract class in Python?",
            """
            An abstract class is a class that **can't be instantiated** and exists to define a common interface for its subclasses. Create one by inheriting from `abc.ABC` and marking methods with `@abstractmethod`:

            ```python
            from abc import ABC, abstractmethod
            class Payment(ABC):
                @abstractmethod
                def pay(self, amount): ...
            ```

            Subclasses must implement every abstract method before they can be instantiated. Abstract classes can also contain normal, shared methods.

            💡 Interview tip: mention that the check happens at instantiation, not at call time; that's the key benefit.
            """,
        ),
        iv(
            "basic",
            "What is operator overloading?",
            """
            Operator overloading means giving operators like `+`, `==` and `<` a custom meaning for your own classes by defining **dunder methods**:

            ```python
            class Money:
                def __init__(self, r): self.r = r
                def __add__(self, o): return Money(self.r + o.r)
            ```

            Now `Money(10) + Money(5)` works. Other examples: `__sub__`, `__mul__`, `__eq__`, `__lt__`, `__len__`, `__getitem__`, `__contains__`.

            💡 Interview tip: add that operators should behave as users expect; don't make `+` do something surprising.
            """,
        ),
        iv(
            "intermediate",
            "How does Python implement interfaces without an `interface` keyword?",
            """
            Three ways:

            1. **Abstract base classes** (`abc.ABC` + `@abstractmethod`): enforced when the object is created.
            2. **Duck typing**: informal; any object with the right methods works.
            3. **Protocols** (`typing.Protocol`, Python 3.8+): structural typing checked by static tools like mypy, with no inheritance required.

            ```python
            from typing import Protocol
            class Speaker(Protocol):
                def speak(self) -> str: ...
            ```

            💡 Interview tip: mentioning `Protocol` shows you're current with modern, type-hinted Python.
            """,
        ),
        iv(
            "intermediate",
            "What should `__add__` return for an unsupported type?",
            """
            Return the special singleton **`NotImplemented`** (not `None`, and don't raise an error yourself):

            ```python
            def __add__(self, other):
                if not isinstance(other, Money):
                    return NotImplemented
                return Money(self.r + other.r)
            ```

            Python then tries the reflected method `other.__radd__(self)`, and if that also fails it raises a clear `TypeError: unsupported operand type(s)`. This lets other classes cooperate with yours.

            💡 Interview tip: mention `__radd__` and why `sum()` needs it (it starts from `0 + first_item`).
            """,
        ),
        iv(
            "intermediate",
            "How can you make your class work with `sum()`?",
            """
            `sum(items)` computes `0 + items[0] + items[1] + ...`. The first step is `0 + Money(...)`, which calls `int.__add__`; it returns `NotImplemented`, so Python calls `Money.__radd__(0)`. Implement `__radd__` to handle the starting 0:

            ```python
            def __radd__(self, other):
                if other == 0:
                    return self
                return self.__add__(other)
            ```

            Alternatively, pass a start value: `sum(items, Money(0))`.

            💡 Interview tip: explaining *why* `sum` needs `__radd__` shows you understand reflected operators.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between overriding and overloading in Python?",
            """
            - **Overriding**: a subclass replaces a parent's method with its own version of the same name. It's the main tool for runtime polymorphism, and Python fully supports it.
            - **Overloading**: several methods with the same name but different parameter lists in one class. Python doesn't support it: a later `def` replaces the earlier one.

            Python covers overloading needs with default arguments, `*args`, or `functools.singledispatchmethod` for type-based dispatch.

            💡 Interview tip: naming `singledispatch` is a strong answer to "so how *would* you overload in Python?".
            """,
        ),
        iv(
            "advanced",
            "What is `functools.total_ordering`?",
            """
            Defining all six comparison methods is tedious. `@total_ordering` generates the rest if you provide `__eq__` and **one** of `__lt__`, `__le__`, `__gt__` or `__ge__`:

            ```python
            from functools import total_ordering

            @total_ordering
            class Student:
                def __init__(self, marks): self.marks = marks
                def __eq__(self, o): return self.marks == o.marks
                def __lt__(self, o): return self.marks < o.marks
            ```

            Now `<=`, `>` and `>=` work, and `sorted(students)` works without a key. Dataclasses offer the same with `@dataclass(order=True)`.

            💡 Interview tip: mention the small performance cost and `dataclass(order=True)` as an alternative.
            """,
        ),
        iv(
            "advanced",
            "What are virtual subclasses and `__subclasshook__` in ABCs?",
            """
            An ABC can accept classes as subclasses **without inheritance**:

            - `MyABC.register(SomeClass)` declares `SomeClass` a **virtual subclass**, so `isinstance(obj, MyABC)` returns True, but no methods are inherited or checked.
            - `__subclasshook__` lets the ABC decide automatically, for example "any class with an `__iter__` method counts".

            This is how `collections.abc.Iterable` recognises your class as iterable just because it defines `__iter__`.

            💡 Interview tip: the `collections.abc.Iterable` example shows you know how the standard library uses this.
            """,
        ),
    ],
    [
        prob(
            "poly-total-area",
            "Total area of shapes",
            "easy",
            """
            `Square` and `Circle` are given, but `Circle.area()` is missing. Implement it as `3.14159 * r * r` rounded to 2 places. `total_area(specs)` builds shapes from specs like `("square", 2)` or `("circle", 1)` and returns the total area rounded to 2 places, using polymorphism (no `if` on the type when summing).

            **Example:** `total_area([("square", 2), ("circle", 1)])` returns `7.14`.
            """,
            "total_area",
            '''
            class Square:
                def __init__(self, side):
                    self.side = side

                def area(self):
                    return self.side * self.side


            class Circle:
                def __init__(self, r):
                    self.r = r

                def area(self):
                    """Return 3.14159 * r * r rounded to 2 places."""
                    return 0


            def total_area(specs):
                shapes = [Square(v) if kind == "square" else Circle(v) for kind, v in specs]
                return round(sum(s.area() for s in shapes), 2)
            ''',
            [
                ("([('square', 2), ('circle', 1)],)", "7.14"),
                ("([('circle', 2)],)", "12.57"),
                ("([],)", "0"),
                ("([('square', 3), ('square', 4)],)", "25"),
                ("([('circle', 0), ('circle', 10), ('square', 1)],)", "315.16"),
            ],
            [
                "`area` only needs one line: `return round(3.14159 * self.r * self.r, 2)`.",
                "`total_area` already calls `s.area()` on every shape; each class supplies its own formula.",
            ],
            '''
            class Square:
                def __init__(self, side):
                    self.side = side

                def area(self):
                    return self.side * self.side


            class Circle:
                def __init__(self, r):
                    self.r = r

                def area(self):
                    """Return 3.14159 * r * r rounded to 2 places."""
                    return round(3.14159 * self.r * self.r, 2)


            def total_area(specs):
                shapes = [Square(v) if kind == "square" else Circle(v) for kind, v in specs]
                return round(sum(s.area() for s in shapes), 2)   # polymorphic call
            ''',
        ),
        prob(
            "poly-money-add",
            "Adding money",
            "medium",
            """
            Complete `Money` so that `+` adds two `Money` objects, and `sum()` works on a list of them (implement `__radd__` to handle the starting `0`). `money_total(amounts)` converts each amount to `Money`, adds them with `sum()` and returns the rupee value.

            **Example:** `money_total([100, 250, 50])` returns `400`.
            """,
            "money_total",
            '''
            class Money:
                def __init__(self, rupees):
                    self.rupees = rupees

                def __add__(self, other):
                    """Return a new Money with the amounts added."""
                    return NotImplemented

                def __radd__(self, other):
                    """Support sum(): 0 + Money."""
                    return NotImplemented


            def money_total(amounts):
                total = sum(Money(a) for a in amounts)
                return total.rupees if isinstance(total, Money) else total
            ''',
            [
                ("([100, 250, 50],)", "400"),
                ("([999],)", "999"),
                ("([],)", "0"),
                ("([0, 0, 0],)", "0"),
                ("([1500, 2499, 1],)", "4000"),
            ],
            [
                "In `__add__`, return `Money(self.rupees + other.rupees)` when `other` is a `Money`.",
                "`sum()` starts with `0 + first`, so `__radd__` should return `self` when `other == 0`, otherwise defer to `__add__`.",
            ],
            '''
            class Money:
                def __init__(self, rupees):
                    self.rupees = rupees

                def __add__(self, other):
                    """Return a new Money with the amounts added."""
                    if not isinstance(other, Money):
                        return NotImplemented
                    return Money(self.rupees + other.rupees)

                def __radd__(self, other):
                    """Support sum(): 0 + Money."""
                    if other == 0:
                        return self             # sum() starts from 0
                    return self.__add__(other)


            def money_total(amounts):
                total = sum(Money(a) for a in amounts)
                return total.rupees if isinstance(total, Money) else total
            ''',
        ),
        prob(
            "poly-abstract-notifier",
            "Notifications via an interface",
            "hard",
            """
            `Notifier` is an abstract class with an abstract `send(message)` method and a normal method `notify(message)` that returns `f"[{self.channel}] " + self.send(message)`.

            Complete two concrete classes:

            - `SMS`: channel `"SMS"`; `send` returns the message cut to the first 20 characters.
            - `Email`: channel `"EMAIL"`; `send` returns `"Subject: PyLearn | " + message`.

            `broadcast(channels, message)` builds notifiers for names like `"sms"` and `"email"` and returns the list of `notify()` results. It also tries to instantiate `Notifier` itself, and appends `"abstract"` to the result when that raises `TypeError`.

            **Example:** `broadcast(["sms"], "Your exam is tomorrow at 10 am")` returns `["[SMS] Your exam is tomorro", "abstract"]`.
            """,
            "broadcast",
            '''
            from abc import ABC, abstractmethod


            class Notifier(ABC):
                channel = "BASE"

                @abstractmethod
                def send(self, message):
                    ...

                def notify(self, message):
                    return f"[{self.channel}] " + self.send(message)


            class SMS(Notifier):
                """Text message: send() returns the first 20 characters."""
                channel = "SMS"
                # implement send()


            class Email(Notifier):
                """Email: send() adds a subject line."""
                channel = "EMAIL"
                # implement send()


            def broadcast(channels, message):
                kinds = {"sms": SMS, "email": Email}
                results = [kinds[c]().notify(message) for c in channels]
                try:
                    Notifier()
                except TypeError:
                    results.append("abstract")
                return results
            ''',
            [
                ('(["sms"], "Your exam is tomorrow at 10 am")', "['[SMS] Your exam is tomorro', 'abstract']"),
                ('(["email"], "Fees due")', "['[EMAIL] Subject: PyLearn | Fees due', 'abstract']"),
                ('([], "nothing")', "['abstract']"),
                ('(["sms", "email"], "Hi")', "['[SMS] Hi', '[EMAIL] Subject: PyLearn | Hi', 'abstract']"),
                ('(["sms"], "")', "['[SMS] ', 'abstract']"),
            ],
            [
                "Each class needs `def send(self, message):`; without it, `SMS()` raises `TypeError` because `send` is still abstract.",
                "SMS: `return message[:20]`. Email: `return \"Subject: PyLearn | \" + message`.",
            ],
            '''
            from abc import ABC, abstractmethod


            class Notifier(ABC):
                channel = "BASE"

                @abstractmethod
                def send(self, message):
                    ...

                def notify(self, message):
                    return f"[{self.channel}] " + self.send(message)


            class SMS(Notifier):
                channel = "SMS"

                def send(self, message):
                    return message[:20]                  # SMS length limit


            class Email(Notifier):
                channel = "EMAIL"

                def send(self, message):
                    return "Subject: PyLearn | " + message


            def broadcast(channels, message):
                kinds = {"sms": SMS, "email": Email}
                results = [kinds[c]().notify(message) for c in channels]
                try:
                    Notifier()
                except TypeError:
                    results.append("abstract")
                return results
            ''',
        ),
    ],
    [
        "Got 'Can't instantiate abstract class'? Ask me which abstract method is still missing.",
        "Writing a long isinstance chain? I'll hint at how polymorphism can replace it.",
        "Want `+` or `len()` to work on your class? Ask me which dunder method to start with.",
        "Is `sum()` failing on your objects? I can nudge you toward `__radd__`.",
    ],
)
