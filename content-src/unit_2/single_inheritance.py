"""Unit II, topic 13: Single inheritance."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    2,
    theory(
        """
        **Inheritance** lets a new class reuse an existing one. A `Car` is a kind of `Vehicle`, so instead of rewriting everything a vehicle has, `Car` **inherits** it and adds only what's special about cars. **Single inheritance** means one child class has exactly one parent. It removes duplicate code and models "is-a" relationships naturally.
        """,
        [
            sec(
                "Parent and child classes",
                """
                Put the parent class in brackets after the child's name: `class Car(Vehicle):`.

                - The **parent** (base or super class) holds what all vehicles share: `brand`, `speed`, `describe()`.
                - The **child** (derived or sub class) automatically gets **every attribute and method** of the parent, and can add its own, such as `seats` or `play_music()`.

                A child object can call parent methods as if they were its own: `my_car.describe()`. When Python looks up an attribute, it checks the object, then the child class, then the parent class.

                Use inheritance when the relationship is truly **is-a** (a Car *is a* Vehicle). If it's **has-a** (a Car *has an* Engine), store the other object as an attribute instead; that's called composition.
                """,
                """
                class Vehicle:                 # parent
                    def __init__(self, brand):
                        self.brand = brand
                    def describe(self):
                        return f"Vehicle by {self.brand}"

                class Car(Vehicle):            # child inherits everything
                    pass

                Car("Tata").describe()         # 'Vehicle by Tata'
                """,
                """
                classDiagram
                    Vehicle <|-- Car
                    class Vehicle {
                        brand
                        describe()
                    }
                    class Car {
                        seats
                        honk()
                    }
                """,
            ),
            sec(
                "super().__init__(): reusing the parent's setup",
                """
                When a child defines its own `__init__`, the parent's `__init__` **does not run automatically**. The child must call it explicitly, or the parent's attributes are never created:

                ```python
                class Car(Vehicle):
                    def __init__(self, brand, seats):
                        super().__init__(brand)   # parent sets self.brand
                        self.seats = seats        # child adds its own
                ```

                `super()` returns a proxy for the parent class, bound to the current object. Calling `super().__init__(...)` lets the parent do its part, and the child then adds the extra attributes. Forgetting this call is the most common inheritance bug: you get `AttributeError: 'Car' object has no attribute 'brand'`.
                """,
                """
                class Car(Vehicle):
                    def __init__(self, brand, seats):
                        super().__init__(brand)
                        self.seats = seats
                """,
            ),
            sec(
                "Method overriding",
                """
                A child can **override** a parent method by defining a method with the **same name**. Python uses the child's version for child objects, while parent objects still use the parent's version.

                Overriding customises behaviour: a `Vehicle.describe()` might say "a vehicle", while `Car.describe()` adds the number of seats.

                You can still **extend** rather than fully replace the parent method by calling it through `super()`:

                `return super().describe() + f" with {self.seats} seats"`

                This keeps the shared part in one place. If the parent's text changes, every child picks up the change automatically.
                """,
                """
                class Car(Vehicle):
                    def describe(self):                     # overrides the parent
                        base = super().describe()           # reuse the parent's version
                        return f"{base} with {self.seats} seats"
                """,
            ),
            sec(
                "isinstance() and issubclass()",
                """
                Because a child *is a* parent, Python treats child objects as instances of both:

                - `isinstance(my_car, Car)` → `True`
                - `isinstance(my_car, Vehicle)` → `True`
                - `isinstance(my_bike, Car)` → `False` if `Bike` also inherits from `Vehicle` but not from `Car`

                `issubclass(Car, Vehicle)` checks the relationship between **classes** rather than objects. Every class ultimately inherits from `object`, so `issubclass(Car, object)` is always `True`.

                This is why code written for a `Vehicle` works with any child class: a function that calls `v.describe()` happily accepts a `Car` or a `Bike`. That flexibility is the foundation of polymorphism.
                """,
                """
                c = Car("Tata", 5)
                isinstance(c, Car)          # True
                isinstance(c, Vehicle)      # True
                issubclass(Car, Vehicle)    # True
                issubclass(Vehicle, Car)    # False
                Car.__bases__               # (<class 'Vehicle'>,)
                """,
            ),
        ],
        [
            "`class Child(Parent):` makes Child inherit all of Parent's attributes and methods.",
            "Inheritance models an is-a relationship; use composition for has-a.",
            "A child's own `__init__` must call `super().__init__(...)` to run the parent's setup.",
            "Defining a method with the same name in the child overrides the parent's version.",
            "`super().method()` reuses the parent's version inside an override.",
            "Child objects pass `isinstance(obj, Parent)`; `issubclass(Child, Parent)` checks classes.",
            "Every class ultimately inherits from `object`.",
        ],
        [
            "Defining `__init__` in the child and forgetting `super().__init__()`, so parent attributes are missing.",
            "Passing `self` explicitly: write `super().__init__(brand)`, not `super().__init__(self, brand)`.",
            "Misspelling the method name when overriding, so the parent's version still runs.",
            "Using inheritance for a has-a relationship (a Car inheriting from Engine).",
        ],
    ),
    [
        ex(
            "Child inherits from parent",
            '''
            class Vehicle:
                def __init__(self, brand, wheels):
                    self.brand = brand
                    self.wheels = wheels

                def describe(self):
                    return f"{self.brand} with {self.wheels} wheels"

                def start(self):
                    return f"{self.brand} engine started"

            class Car(Vehicle):
                def honk(self):
                    return "Beep beep!"

            my_car = Car("Maruti", 4)
            print(my_car.describe())     # inherited
            print(my_car.start())        # inherited
            print(my_car.honk())         # Car's own method
            ''',
            """
            `Car` has no `__init__`, `describe` or `start` of its own, yet `my_car` can use all three because they are inherited from `Vehicle`. `honk` exists only in `Car`. Python looks for each method first in `Car`, then in `Vehicle`.
            """,
        ),
        ex(
            "super().__init__ to extend setup",
            '''
            class Vehicle:
                def __init__(self, brand, wheels):
                    self.brand = brand
                    self.wheels = wheels

            class Car(Vehicle):
                def __init__(self, brand, seats, fuel="petrol"):
                    super().__init__(brand, 4)       # parent sets brand, wheels
                    self.seats = seats               # child's extra data
                    self.fuel = fuel

            nexon = Car("Tata Nexon", 5, fuel="electric")
            print(nexon.brand, nexon.wheels, nexon.seats, nexon.fuel)
            print(vars(nexon))
            ''',
            """
            `Car` needs extra data, so it defines its own `__init__`. It first calls `super().__init__(brand, 4)` so `Vehicle` can set `brand` and `wheels`, then adds `seats` and `fuel`. `vars()` shows every attribute stored on the object, both the parent's and the child's.
            """,
        ),
        ex(
            "Method overriding with super()",
            '''
            class Vehicle:
                def __init__(self, brand):
                    self.brand = brand

                def describe(self):
                    return f"{self.brand}"

                def toll(self):
                    return 50

            class Truck(Vehicle):
                def __init__(self, brand, load_tonnes):
                    super().__init__(brand)
                    self.load = load_tonnes

                def describe(self):                       # override, reusing the parent
                    return f"{super().describe()} truck carrying {self.load} t"

                def toll(self):                           # override, replacing fully
                    return 50 + 30 * self.load

            for v in [Vehicle("Activa"), Truck("Ashok Leyland", 12)]:
                print(f"{v.describe():<38} toll: Rs {v.toll()}")
            ''',
            """
            `Truck` overrides both methods. Its `describe` **extends** the parent's text by calling `super().describe()`, while its `toll` **replaces** the calculation entirely. The loop calls the same method names on both objects, and each object uses its own class's version.
            """,
        ),
        ex(
            "isinstance and issubclass",
            '''
            class Vehicle:
                pass

            class Car(Vehicle):
                pass

            class Bike(Vehicle):
                pass

            car, bike = Car(), Bike()
            print("car is a Car:", isinstance(car, Car))
            print("car is a Vehicle:", isinstance(car, Vehicle))
            print("bike is a Car:", isinstance(bike, Car))
            print("Car subclass of Vehicle:", issubclass(Car, Vehicle))
            print("Vehicle subclass of Car:", issubclass(Vehicle, Car))
            print("Car's parent:", Car.__bases__[0].__name__)
            print("Everything inherits from object:", issubclass(Bike, object))
            ''',
            """
            A `Car` object is an instance of `Car` **and** of its parent `Vehicle`, but a `Bike` isn't a `Car`, because they are siblings. `issubclass` checks the relationship between classes, and `__bases__` lists a class's direct parents. Every class inherits from `object` at the top.
            """,
        ),
    ],
    [
        mcq(
            "Which line makes `Car` inherit from `Vehicle`?",
            ["class Car(Vehicle):", "class Vehicle(Car):", "class Car inherits Vehicle:", "class Car: Vehicle"],
            "class Car(Vehicle):",
            "The parent class goes in brackets after the child's name.",
        ),
        mcq(
            "A child class defines its own `__init__` but never calls `super().__init__()`. What happens?",
            [
                "The parent's __init__ doesn't run, so its attributes are missing",
                "Python calls the parent's __init__ automatically anyway",
                "It's a SyntaxError",
                "The child's __init__ is ignored",
            ],
            "The parent's __init__ doesn't run, so its attributes are missing",
            "Defining `__init__` in the child replaces the parent's. Accessing a parent attribute later raises `AttributeError`.",
        ),
        mcq(
            "What is method overriding?",
            [
                "A child class defining a method with the same name as its parent's",
                "Calling a method twice",
                "Defining two methods with the same name in one class",
                "Deleting a parent method",
            ],
            "A child class defining a method with the same name as its parent's",
            "The child's version replaces the parent's for child objects, while parent objects keep the original.",
        ),
        mcq(
            "If `class Car(Vehicle)`, what is `isinstance(Car(), Vehicle)`?",
            ["True", "False", "TypeError", "None"],
            "True",
            "A child object is also an instance of its parent class, because a Car *is a* Vehicle.",
        ),
        out(
            "What is printed?",
            '''
            class Animal:
                def sound(self):
                    return "..."

            class Dog(Animal):
                def sound(self):
                    return "Woof"

            print(Animal().sound(), Dog().sound())
            ''',
            "`Dog` overrides `sound`, so a Dog object uses its own version, while an Animal object uses the parent's.",
        ),
        out(
            "What is the output?",
            '''
            class Person:
                def __init__(self, name):
                    self.name = name

            class Student(Person):
                def __init__(self, name, roll):
                    super().__init__(name)
                    self.roll = roll

            s = Student("Asha", 7)
            print(s.name, s.roll)
            ''',
            "`super().__init__(name)` lets `Person` set `name`, then `Student` adds `roll`, so both attributes exist.",
        ),
        out(
            "What does this print?",
            '''
            class Shape:
                def label(self):
                    return "shape"

            class Circle(Shape):
                def label(self):
                    return "round " + super().label()

            print(Circle().label())
            ''',
            "`Circle.label` calls the parent's `label()` through `super()` and puts `round ` in front of its result.",
        ),
        fill(
            "Fill in the blank so the child runs the parent's setup.",
            '''
            class Account:
                def __init__(self, owner):
                    self.owner = owner

            class Savings(Account):
                def __init__(self, owner, rate):
                    ____.__init__(owner)
                    self.rate = rate

            print(Savings("Ravi", 4).owner)
            ''',
            "super()",
            "`super()` gives access to the parent class's methods, so `super().__init__(owner)` runs `Account.__init__`.",
        ),
        fill(
            "Fill in the built-in that checks whether one class inherits from another.",
            '''
            class A:
                pass

            class B(A):
                pass

            print(____(B, A))
            ''',
            "issubclass",
            "`issubclass(B, A)` compares two classes and returns True when B inherits from A.",
        ),
        fill(
            "Fill in the parent class name so `Laptop` inherits `power_on()`.",
            '''
            class Device:
                def power_on(self):
                    return "on"

            class Laptop(____):
                pass

            print(Laptop().power_on())
            ''',
            "Device",
            "Putting `Device` in brackets makes `Laptop` a child of `Device`, so it inherits `power_on()`.",
        ),
    ],
    [
        iv(
            "basic",
            "What is inheritance and why is it useful?",
            """
            **Inheritance** lets a class (the child) acquire the attributes and methods of another class (the parent). Benefits:

            - **Code reuse**: shared logic is written once, in the parent.
            - **Extensibility**: children add or customise behaviour without touching the parent.
            - **Natural modelling** of is-a relationships (a `SavingsAccount` is an `Account`).
            - It enables **polymorphism**: code written for the parent works with any child.

            ```python
            class Savings(Account):
                pass
            ```

            💡 Interview tip: mention that overusing inheritance creates rigid hierarchies; "prefer composition" shows maturity.
            """,
        ),
        iv(
            "basic",
            "What does `super()` do?",
            """
            `super()` returns a proxy object that delegates method calls to the **parent class** (more precisely, the next class in the MRO), bound to the current instance. It's mainly used to:

            - call the parent's `__init__` from the child's `__init__`
            - extend an overridden method instead of rewriting it

            ```python
            def __init__(self, name, roll):
                super().__init__(name)
                self.roll = roll
            ```

            It avoids hard-coding the parent's name, which makes refactoring and multiple inheritance safer.

            💡 Interview tip: say "next in the MRO", not just "the parent"; it's the precise definition.
            """,
        ),
        iv(
            "basic",
            "What is the difference between method overloading and overriding?",
            """
            - **Overriding**: a child class redefines a method that exists in its parent. Python fully supports it.
            - **Overloading**: several methods with the same name but different parameters in **one** class. Python **doesn't** support this directly; the last definition wins.

            Python achieves overloading-like behaviour with default arguments, `*args`/`**kwargs`, or `functools.singledispatch` for type-based dispatch.

            💡 Interview tip: many candidates claim Python supports overloading; correctly saying it doesn't stands out.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `isinstance()` and `issubclass()`?",
            """
            - `isinstance(obj, Class)` checks an **object**: is it an instance of `Class` or one of its subclasses?
            - `issubclass(Child, Parent)` checks two **classes**: does `Child` inherit from `Parent`?

            ```python
            isinstance(Car("Tata"), Vehicle)   # True
            issubclass(Car, Vehicle)           # True
            ```

            Both accept a tuple of classes, and a class counts as a subclass of itself.

            💡 Interview tip: add "a class is a subclass of itself" (`issubclass(Car, Car)` is True); it's a neat edge case.
            """,
        ),
        iv(
            "intermediate",
            "What happens if a child class doesn't define `__init__`?",
            """
            It **inherits** the parent's `__init__`, so creating a child object requires the same arguments as the parent:

            ```python
            class Vehicle:
                def __init__(self, brand):
                    self.brand = brand
            class Bike(Vehicle):
                pass
            Bike("Hero").brand   # 'Hero'
            ```

            If the child **does** define `__init__`, it replaces the parent's completely, and the child must call `super().__init__()` to keep the parent's setup.

            💡 Interview tip: contrast the two cases in one answer; it shows you understand method lookup.
            """,
        ),
        iv(
            "intermediate",
            "Inheritance or composition: how do you choose?",
            """
            - **Inheritance** (is-a): `Car(Vehicle)`. Use it when the child truly is a specialised version of the parent and should be usable wherever the parent is expected.
            - **Composition** (has-a): `self.engine = Engine()`. Use it when an object is made of other objects.

            Composition is usually more flexible: parts can be swapped (a petrol or an electric engine) and classes stay loosely coupled. Deep inheritance trees become fragile, because changes in a parent ripple down to every child.

            💡 Interview tip: quote the design principle "favour composition over inheritance" and give one example of each.
            """,
        ),
        iv(
            "intermediate",
            "Can a child class access the parent's private attributes?",
            """
            Attributes with **one underscore** (`_balance`) are only private by convention, so a child can access them normally. Attributes with **two underscores** (`__pin`) are **name-mangled** to `_Parent__pin`, so inside the child `self.__pin` looks for `_Child__pin` and fails.

            ```python
            class Account:
                def __init__(self):
                    self._balance = 0   # child can use it
                    self.__pin = 1234   # stored as _Account__pin
            ```

            Use a single underscore for "protected" members you expect children to use.

            💡 Interview tip: explaining name mangling with the actual mangled name shows deep understanding.
            """,
        ),
        iv(
            "intermediate",
            "How do you call a parent method that the child has overridden?",
            """
            Inside the child, use `super().method(...)`:

            ```python
            class Truck(Vehicle):
                def describe(self):
                    return super().describe() + " (heavy)"
            ```

            From outside, you can call the parent's version explicitly: `Vehicle.describe(truck)`. Prefer `super()` inside classes, because it follows the MRO correctly when multiple inheritance is involved.

            💡 Interview tip: mention the explicit `Parent.method(obj)` form; it's also how `self` works under the hood.
            """,
        ),
        iv(
            "advanced",
            "What is the Liskov Substitution Principle?",
            """
            The **LSP** (the "L" in SOLID) says objects of a subclass should be usable **anywhere** the parent is expected, without breaking the program. A child may extend behaviour but must not weaken the parent's promises: it shouldn't demand stricter inputs, return incompatible results or raise unexpected errors.

            The classic violation is a `Square` inheriting from `Rectangle`: setting a square's width also changes its height, which breaks code that sets width and height independently.

            💡 Interview tip: the Square/Rectangle example is the textbook illustration; use it.
            """,
        ),
        iv(
            "advanced",
            "What is `__init_subclass__` used for?",
            """
            `__init_subclass__` is a class method that Python calls on a **parent** whenever a new **subclass** is created. It lets a base class register or validate its children without needing a metaclass:

            ```python
            class Plugin:
                registry = {}
                def __init_subclass__(cls, **kwargs):
                    super().__init_subclass__(**kwargs)
                    Plugin.registry[cls.__name__] = cls

            class PdfExport(Plugin): pass
            # Plugin.registry == {'PdfExport': PdfExport}
            ```

            It's used in plugin systems and frameworks to automatically collect subclasses.

            💡 Interview tip: mention it as the simpler alternative to metaclasses; that framing impresses.
            """,
        ),
    ],
    [
        prob(
            "inherit-employee-salary",
            "Employee and Manager",
            "easy",
            """
            `Employee` has `name` and `salary` and a method `annual()` that returns `salary * 12`. Complete `Manager(Employee)`, which adds a `bonus` and overrides `annual()` to return `salary * 12 + bonus`.

            `manager_annual(name, salary, bonus)` creates a `Manager` and returns `annual()`.

            **Example:** `manager_annual("Meera", 50000, 100000)` returns `700000`.
            """,
            "manager_annual",
            '''
            class Employee:
                def __init__(self, name, salary):
                    self.name = name
                    self.salary = salary

                def annual(self):
                    return self.salary * 12


            class Manager(Employee):
                def __init__(self, name, salary, bonus):
                    """Set up the employee part, then the bonus."""
                    super().__init__(name, salary)
                    self.bonus = bonus


            def manager_annual(name, salary, bonus):
                """Return the manager's annual pay."""
                return Manager(name, salary, bonus).annual()
            ''',
            [
                ('("Meera", 50000, 100000)', "700000"),
                ('("Dev", 30000, 0)', "360000"),
                ('("Zero", 0, 5000)', "5000"),
                ('("Lata", 100000, 250000)', "1450000"),
                ('("Om", 1, 1)', "13"),
            ],
            [
                "Override `annual` in `Manager` with the same name.",
                "Reuse the parent: `return super().annual() + self.bonus`.",
            ],
            '''
            class Employee:
                def __init__(self, name, salary):
                    self.name = name
                    self.salary = salary

                def annual(self):
                    return self.salary * 12


            class Manager(Employee):
                def __init__(self, name, salary, bonus):
                    """Set up the employee part, then the bonus."""
                    super().__init__(name, salary)
                    self.bonus = bonus

                def annual(self):
                    # extend the parent's calculation instead of repeating it
                    return super().annual() + self.bonus


            def manager_annual(name, salary, bonus):
                """Return the manager's annual pay."""
                return Manager(name, salary, bonus).annual()
            ''',
        ),
        prob(
            "inherit-shape-area",
            "Shapes with areas",
            "medium",
            """
            `Shape` has a `name` and an `area()` that returns `0`. Complete two children:

            - `Rectangle(width, height)` with name `"rectangle"`
            - `Circle(radius)` with name `"circle"`, area `3.14159 * r * r`

            Each must call `super().__init__(name)`. `describe(kind, *dims)` builds the shape and returns `f"{name}: {area rounded to 2}"`.

            **Example:** `describe("circle", 2)` returns `"circle: 12.57"`.
            """,
            "describe",
            '''
            class Shape:
                def __init__(self, name):
                    self.name = name

                def area(self):
                    return 0


            class Rectangle(Shape):
                def __init__(self, width, height):
                    """Call the parent with the name, then store the sides."""
                    pass


            class Circle(Shape):
                def __init__(self, radius):
                    """Call the parent with the name, then store the radius."""
                    pass


            def describe(kind, *dims):
                """Return '<name>: <area rounded to 2>'."""
                shape = Rectangle(*dims) if kind == "rectangle" else Circle(*dims)
                return f"{shape.name}: {round(shape.area(), 2)}"
            ''',
            [
                ('("circle", 2)', "'circle: 12.57'"),
                ('("rectangle", 3, 4)', "'rectangle: 12'"),
                ('("circle", 0)', "'circle: 0.0'"),
                ('("rectangle", 2.5, 2)', "'rectangle: 5.0'"),
                ('("circle", 10)', "'circle: 314.16'"),
            ],
            [
                "In each child's `__init__`, first call `super().__init__(\"rectangle\")` (or `\"circle\"`), then store the dimensions on `self`.",
                "Override `area()` in each child; the parent's version returning 0 is only a fallback.",
            ],
            '''
            class Shape:
                def __init__(self, name):
                    self.name = name

                def area(self):
                    return 0


            class Rectangle(Shape):
                def __init__(self, width, height):
                    """Call the parent with the name, then store the sides."""
                    super().__init__("rectangle")
                    self.width = width
                    self.height = height

                def area(self):
                    return self.width * self.height


            class Circle(Shape):
                def __init__(self, radius):
                    """Call the parent with the name, then store the radius."""
                    super().__init__("circle")
                    self.radius = radius

                def area(self):
                    return 3.14159 * self.radius * self.radius


            def describe(kind, *dims):
                """Return '<name>: <area rounded to 2>'."""
                shape = Rectangle(*dims) if kind == "rectangle" else Circle(*dims)
                return f"{shape.name}: {round(shape.area(), 2)}"
            ''',
        ),
        prob(
            "inherit-savings-account",
            "Savings account rules",
            "hard",
            """
            `Account` supports `deposit(amount)` and `withdraw(amount)` (a withdrawal larger than the balance is refused and returns `False`; successful operations return `True`).

            Complete `SavingsAccount(Account)`:

            - it keeps a **minimum balance** of ₹1000, so a withdrawal is refused if it would take the balance below 1000,
            - it allows at most **3 withdrawals**; further ones are refused,
            - reuse the parent's `withdraw` through `super()` for the actual subtraction.

            `run(opening, ops)` applies operations like `("w", 500)` or `("d", 200)` and returns `(balance, number of refused operations)`.

            **Example:** `run(5000, [("w", 1000), ("w", 3500), ("d", 500)])` returns `(4500, 1)`.
            """,
            "run",
            '''
            class Account:
                def __init__(self, balance):
                    self.balance = balance

                def deposit(self, amount):
                    self.balance += amount
                    return True

                def withdraw(self, amount):
                    if amount > self.balance:
                        return False
                    self.balance -= amount
                    return True


            class SavingsAccount(Account):
                MIN_BALANCE = 1000
                MAX_WITHDRAWALS = 3

                def __init__(self, balance):
                    """Set up the account and the withdrawal counter."""
                    super().__init__(balance)

                def withdraw(self, amount):
                    """Refuse if over the limit or below the minimum balance; otherwise use the parent."""
                    return super().withdraw(amount)


            def run(opening, ops):
                """Apply ('d'|'w', amount) operations; return (balance, refused count)."""
                acc = SavingsAccount(opening)
                refused = 0
                for kind, amount in ops:
                    ok = acc.deposit(amount) if kind == "d" else acc.withdraw(amount)
                    refused += not ok
                return acc.balance, refused
            ''',
            [
                ("(5000, [('w', 1000), ('w', 3500), ('d', 500)])", "(4500, 1)"),
                ("(2000, [('w', 100), ('w', 100), ('w', 100), ('w', 100)])", "(1700, 1)"),
                ("(1000, [])", "(1000, 0)"),
                ("(1500, [('w', 600), ('d', 1000), ('w', 1500)])", "(1000, 1)"),
                ("(10000, [('w', 9000), ('w', 9001), ('w', 1), ('w', 1), ('w', 1), ('d', 5)])", "(1005, 4)"),
            ],
            [
                "Add `self.withdrawals = 0` in `__init__` (after calling `super().__init__`).",
                "In `withdraw`, return `False` early when `self.withdrawals >= 3` or `self.balance - amount < 1000`; otherwise call `super().withdraw(amount)` and count it if it succeeded.",
            ],
            '''
            class Account:
                def __init__(self, balance):
                    self.balance = balance

                def deposit(self, amount):
                    self.balance += amount
                    return True

                def withdraw(self, amount):
                    if amount > self.balance:
                        return False
                    self.balance -= amount
                    return True


            class SavingsAccount(Account):
                MIN_BALANCE = 1000
                MAX_WITHDRAWALS = 3

                def __init__(self, balance):
                    """Set up the account and the withdrawal counter."""
                    super().__init__(balance)
                    self.withdrawals = 0

                def withdraw(self, amount):
                    """Refuse if over the limit or below the minimum balance; otherwise use the parent."""
                    if self.withdrawals >= self.MAX_WITHDRAWALS:
                        return False                              # too many withdrawals
                    if self.balance - amount < self.MIN_BALANCE:
                        return False                              # would break the minimum
                    ok = super().withdraw(amount)                 # parent does the subtraction
                    if ok:
                        self.withdrawals += 1
                    return ok


            def run(opening, ops):
                """Apply ('d'|'w', amount) operations; return (balance, refused count)."""
                acc = SavingsAccount(opening)
                refused = 0
                for kind, amount in ops:
                    ok = acc.deposit(amount) if kind == "d" else acc.withdraw(amount)
                    refused += not ok
                return acc.balance, refused
            ''',
        ),
    ],
    [
        "AttributeError on a parent attribute? Ask me whether your child's __init__ calls super().",
        "Want to reuse a parent method inside an override? I'll hint at how super() helps.",
        "Not sure if inheritance fits? Describe the two things and I'll help you check is-a vs has-a.",
        "Ask me to trace which version of a method runs for a given object.",
    ],
)
