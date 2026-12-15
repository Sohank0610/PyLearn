"""Unit II, topic 14: Multilevel inheritance."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    2,
    theory(
        """
        In **multilevel inheritance** a class inherits from a class that itself inherits from another: `Person → Employee → Manager`. Each level adds something, and the bottom class gets **everything** from all the levels above it. Understanding how Python searches these levels (the **MRO**) and how `super()` passes work up the chain is essential for real-world class hierarchies.
        """,
        [
            sec(
                "A → B → C chains",
                """
                A multilevel chain links classes one after another:

                - `Person` has `name` and `introduce()`.
                - `Employee(Person)` adds `salary` and `pay_slip()`.
                - `Manager(Employee)` adds `team` and `team_size()`.

                A `Manager` object has `name`, `salary` **and** `team`, and can call `introduce()`, `pay_slip()` and `team_size()`. Each class is the child of the one above and the parent of the one below.

                Keep chains **short**, usually two or three levels. Deep hierarchies are hard to understand, because to know what a bottom class does you must read every class above it.
                """,
                """
                class Person: ...
                class Employee(Person): ...
                class Manager(Employee): ...

                issubclass(Manager, Person)   # True: grandparent counts
                """,
                """
                classDiagram
                    Person <|-- Employee
                    Employee <|-- Manager
                    class Person {
                        name
                        introduce()
                    }
                    class Employee {
                        salary
                        pay_slip()
                    }
                    class Manager {
                        team
                        team_size()
                    }
                """,
            ),
            sec(
                "Method Resolution Order (MRO)",
                """
                When you call `m.introduce()`, Python searches for `introduce` in a fixed order called the **Method Resolution Order**:

                `Manager → Employee → Person → object`

                It uses the **first** match it finds. That's why a method defined lower down **overrides** the same method higher up: the lower class is searched first.

                You can inspect the order with `Manager.__mro__` (a tuple of classes) or `Manager.mro()` (a list). For single and multilevel inheritance the MRO is simply the chain from bottom to top, ending at `object`, the root of every class. With multiple inheritance Python computes it with the **C3 linearisation** algorithm.
                """,
                """
                [c.__name__ for c in Manager.__mro__]
                # ['Manager', 'Employee', 'Person', 'object']
                """,
            ),
            sec(
                "super() through the levels",
                """
                Each `__init__` should call `super().__init__(...)` with the arguments **its parent** needs, then add its own attributes:

                - `Manager.__init__` calls `Employee.__init__` (via `super()`), then sets `team`.
                - `Employee.__init__` calls `Person.__init__`, then sets `salary`.
                - `Person.__init__` sets `name`.

                The calls go **up** the chain, and the attributes are set as each call finishes, so the topmost class's setup completes first.

                The same works for ordinary methods: `Manager.describe()` can call `super().describe()`, which itself calls its parent's version, and so on, building a combined result level by level. If any class in the chain forgets to call `super()`, everything above it is skipped.
                """,
                """
                class Manager(Employee):
                    def __init__(self, name, salary, team):
                        super().__init__(name, salary)   # Employee -> Person
                        self.team = team
                """,
            ),
            sec(
                "Multilevel vs multiple inheritance",
                """
                - **Multilevel**: a **chain**. Each class has exactly **one** parent: `C(B)`, `B(A)`.
                - **Multiple**: one class has **several** parents at once: `class Duck(Flyer, Swimmer):`.

                With multiple inheritance, the MRO decides which parent's method wins when both define the same name, which can surprise you (the "diamond problem", when two parents share a grandparent). Python handles it safely with C3 linearisation: every class appears once, children come before parents, and the parents' order in the brackets is respected.

                Multilevel chains are easier to reason about. Use multiple inheritance mainly for small **mixin** classes that add one focused ability (such as `JsonMixin` adding `to_json()`).
                """,
                """
                # multilevel: a chain
                class A: ...
                class B(A): ...
                class C(B): ...

                # multiple: two parents
                class Flyer: ...
                class Swimmer: ...
                class Duck(Flyer, Swimmer): ...
                """,
            ),
        ],
        [
            "Multilevel inheritance is a chain: C inherits from B, which inherits from A.",
            "The bottom class gets the attributes and methods of every level above it.",
            "The MRO is the order Python searches classes; inspect it with `Class.__mro__`.",
            "The first class in the MRO that defines a method wins, so lower levels override higher ones.",
            "Each level's `__init__` should call `super().__init__()` with what its parent needs.",
            "Multiple inheritance means several parents at once; Python orders them with C3 linearisation.",
            "Keep hierarchies shallow; prefer composition or mixins for extra abilities.",
        ],
        [
            "Forgetting `super().__init__()` at one level, which silently skips the setup of every class above.",
            "Passing the wrong arguments up the chain, which raises a `TypeError` in a parent's `__init__`.",
            "Confusing multilevel (a chain) with multiple (several parents) inheritance.",
            "Building deep five-level hierarchies that nobody can follow.",
        ],
    ),
    [
        ex(
            "Person -> Employee -> Manager",
            '''
            class Person:
                def __init__(self, name):
                    self.name = name
                def introduce(self):
                    return f"Hi, I'm {self.name}"

            class Employee(Person):
                def __init__(self, name, salary):
                    super().__init__(name)
                    self.salary = salary
                def pay_slip(self):
                    return f"{self.name} earns Rs {self.salary:,} a month"

            class Manager(Employee):
                def __init__(self, name, salary, team):
                    super().__init__(name, salary)
                    self.team = team
                def team_size(self):
                    return f"{self.name} manages {len(self.team)} people"

            m = Manager("Meera", 120000, ["Asha", "Ravi", "Kabir"])
            print(m.introduce())      # from Person
            print(m.pay_slip())       # from Employee
            print(m.team_size())      # Manager's own
            ''',
            """
            `Manager` inherits from `Employee`, which inherits from `Person`, so a manager can use methods from all three levels. Each `__init__` passes the right arguments up with `super()`, so `name`, `salary` and `team` are all set on the same object.
            """,
        ),
        ex(
            "Inspecting the MRO",
            '''
            class Person:
                def role(self):
                    return "person"

            class Employee(Person):
                def role(self):
                    return "employee"

            class Manager(Employee):
                pass

            print("MRO:", [cls.__name__ for cls in Manager.__mro__])
            m = Manager()
            print("m.role() ->", m.role())
            print("Defined in:", next(c.__name__ for c in Manager.__mro__ if "role" in c.__dict__))
            print("Manager is a Person?", isinstance(m, Person))
            ''',
            """
            `Manager.__mro__` lists the search order: Manager, Employee, Person, object. `Manager` has no `role` of its own, so Python finds `Employee.role` first and never reaches `Person.role`. The `next(...)` line walks the MRO to report which class actually defines the method.
            """,
        ),
        ex(
            "super() through every level",
            '''
            class Person:
                def __init__(self, name):
                    print("  Person.__init__")
                    self.name = name
                def describe(self):
                    return self.name

            class Employee(Person):
                def __init__(self, name, dept):
                    print("  Employee.__init__")
                    super().__init__(name)
                    self.dept = dept
                def describe(self):
                    return f"{super().describe()} | {self.dept}"

            class Manager(Employee):
                def __init__(self, name, dept, reports):
                    print("  Manager.__init__")
                    super().__init__(name, dept)
                    self.reports = reports
                def describe(self):
                    return f"{super().describe()} | {self.reports} reports"

            print("Creating:")
            boss = Manager("Arjun", "Sales", 8)
            print(boss.describe())
            ''',
            """
            The printed trace shows the `__init__` calls travelling up the chain: Manager → Employee → Person. `describe()` works the same way: each level calls `super().describe()` and adds its own part, so the final text combines all three levels.
            """,
        ),
        ex(
            "Multilevel vs multiple inheritance",
            '''
            class Animal:
                def move(self):
                    return "moves"

            class Bird(Animal):                 # multilevel: Animal -> Bird -> Parrot
                def move(self):
                    return "flies"

            class Parrot(Bird):
                pass

            class Swimmer:
                def move(self):
                    return "swims"

            class Duck(Bird, Swimmer):          # multiple: two parents
                pass

            print("Parrot:", Parrot().move(), [c.__name__ for c in Parrot.__mro__])
            print("Duck:  ", Duck().move(), [c.__name__ for c in Duck.__mro__])
            ''',
            """
            `Parrot` is a simple chain, so its MRO runs straight up to `object`. `Duck` has **two** parents; Python's C3 linearisation puts `Bird` (listed first) and its parent `Animal` before `Swimmer`, so `Duck().move()` finds `Bird.move` first and returns "flies".
            """,
        ),
    ],
    [
        mcq(
            "In `class A`, `class B(A)`, `class C(B)`, which classes' methods can a `C` object use?",
            ["C, B and A", "Only C", "C and B only", "Only A"],
            "C, B and A",
            "Inheritance passes down through every level, so `C` gets everything from `B` and, through `B`, from `A`.",
        ),
        mcq(
            "What does `Manager.__mro__` show?",
            [
                "The order in which Python searches classes for attributes",
                "The list of Manager objects",
                "The methods defined in Manager",
                "The memory address of Manager",
            ],
            "The order in which Python searches classes for attributes",
            "The Method Resolution Order lists the classes from the class itself up to `object`, in search order.",
        ),
        mcq(
            "Which is an example of **multiple** inheritance rather than multilevel?",
            ["class Duck(Bird, Swimmer):", "class C(B): with class B(A):", "class Car(Vehicle):", "class Manager(Employee):"],
            "class Duck(Bird, Swimmer):",
            "Multiple inheritance means one class lists several parents. The others each have a single parent.",
        ),
        mcq(
            "In a chain A → B → C, `C.__init__` doesn't call `super().__init__()`. What happens to A's attributes?",
            ["They are never set", "Python sets them automatically", "Only B's attributes are missing", "A SyntaxError is raised"],
            "They are never set",
            "Skipping `super()` in C means B's `__init__` never runs, so the call to A's `__init__` inside it never happens either.",
        ),
        out(
            "What is printed?",
            '''
            class A:
                def hello(self):
                    return "A"
            class B(A):
                pass
            class C(B):
                pass

            print(C().hello(), [k.__name__ for k in C.__mro__][:3])
            ''',
            "Neither C nor B defines `hello`, so Python finds it in A. The first three classes in the MRO are C, B and A.",
        ),
        out(
            "What is the output?",
            '''
            class Base:
                def tag(self):
                    return "base"
            class Mid(Base):
                def tag(self):
                    return "mid+" + super().tag()
            class Top(Mid):
                def tag(self):
                    return "top+" + super().tag()

            print(Top().tag())
            ''',
            "Each level adds its prefix and asks `super()` for the rest, so the result builds up as `top+mid+base`.",
        ),
        out(
            "What does this print?",
            '''
            class Person:
                def __init__(self, name):
                    self.name = name
            class Student(Person):
                pass
            class Topper(Student):
                pass

            t = Topper("Asha")
            print(t.name, isinstance(t, Person))
            ''',
            "Neither child defines `__init__`, so `Topper` inherits `Person.__init__` through `Student`. The object is also an instance of the grandparent class.",
        ),
        fill(
            "Fill in the attribute that holds the method resolution order.",
            '''
            class A:
                pass
            class B(A):
                pass

            print([c.__name__ for c in B.____])
            ''',
            "__mro__",
            "`B.__mro__` is a tuple of classes in search order: B, A, object.",
        ),
        fill(
            "Fill in the parent so `Manager` inherits from `Employee`.",
            '''
            class Person:
                pass
            class Employee(Person):
                pass
            class Manager(____):
                pass

            print(issubclass(Manager, Person))
            ''',
            "Employee",
            "`Manager(Employee)` continues the chain, and because `Employee` inherits from `Person`, so does `Manager`.",
        ),
        fill(
            "Fill in the call so each level passes the name upward.",
            '''
            class Person:
                def __init__(self, name):
                    self.name = name
            class Employee(Person):
                def __init__(self, name, salary):
                    ____(name)
                    self.salary = salary

            print(Employee("Dev", 900).name)
            ''',
            "super().__init__",
            "`super().__init__(name)` runs the parent's initialiser, so `name` gets set before `salary` is added.",
        ),
    ],
    [
        iv(
            "basic",
            "What is multilevel inheritance? Give an example.",
            """
            Multilevel inheritance is a **chain** of single inheritance: a class inherits from a child of another class.

            ```python
            class Person: ...
            class Employee(Person): ...
            class Manager(Employee): ...
            ```

            `Manager` inherits from `Employee`, which inherits from `Person`, so a `Manager` gets the attributes and methods of all three. Each level specialises the one above it.

            💡 Interview tip: a grandparent-parent-child analogy explains it in one sentence.
            """,
        ),
        iv(
            "basic",
            "What are the types of inheritance in Python?",
            """
            1. **Single**: one child, one parent (`B(A)`).
            2. **Multilevel**: a chain (`C(B)`, `B(A)`).
            3. **Hierarchical**: several children share one parent (`Car(Vehicle)`, `Bike(Vehicle)`).
            4. **Multiple**: one child with several parents (`Duck(Flyer, Swimmer)`).
            5. **Hybrid**: a combination of the above.

            Python supports all of them, and the MRO determines lookup order in every case.

            💡 Interview tip: list all five quickly; many candidates forget hierarchical and hybrid.
            """,
        ),
        iv(
            "basic",
            "What is the MRO in Python?",
            """
            The **Method Resolution Order** is the sequence of classes Python searches when you access an attribute or call a method. It starts at the object's class, moves up through its parents and ends at `object`. The first class that defines the name wins.

            ```python
            Manager.__mro__
            # (Manager, Employee, Person, object)
            ```

            Also available as `Manager.mro()`. `super()` uses the MRO to decide which class comes "next".

            💡 Interview tip: connect MRO to `super()`; it's what makes the explanation complete.
            """,
        ),
        iv(
            "basic",
            "Does a grandchild class inherit the grandparent's methods?",
            """
            Yes. Inheritance is **transitive**: if `Manager(Employee)` and `Employee(Person)`, then `Manager` has access to everything in `Person` too, unless something lower down overrides it. `isinstance(manager, Person)` and `issubclass(Manager, Person)` are both `True`.

            💡 Interview tip: use the word "transitive"; it's precise and shows a mathematical way of thinking.
            """,
        ),
        iv(
            "intermediate",
            "How does `super()` work in a multilevel chain?",
            """
            `super()` returns the **next class in the MRO** of the object's actual type, not simply the parent written in the class definition. In a chain `Manager → Employee → Person`, calling `super().__init__()` in each class passes control upward one step at a time:

            ```python
            class Employee(Person):
                def __init__(self, name, salary):
                    super().__init__(name)   # -> Person.__init__
                    self.salary = salary
            ```

            Every level must call `super()`, or the chain breaks and the classes above are skipped.

            💡 Interview tip: stress "next in the MRO"; it's the key to understanding cooperative multiple inheritance too.
            """,
        ),
        iv(
            "intermediate",
            "What is the diamond problem and how does Python solve it?",
            """
            The **diamond problem** happens when a class inherits from two classes that share a common parent:

            ```
                A
               / \\
              B   C
               \\ /
                D
            ```

            If B and C both override a method of A, which one does D use, and does A run twice? Python solves it with **C3 linearisation**: `D.__mro__` is `D, B, C, A, object`, so every class appears **once**, children come before parents and the left-to-right order of bases is kept. With cooperative `super()` calls, A's method runs exactly once.

            💡 Interview tip: write out the diamond's MRO; it shows you can apply the rule, not just name it.
            """,
        ),
        iv(
            "intermediate",
            "When would you use a mixin?",
            """
            A **mixin** is a small class that adds one focused ability and isn't meant to be used on its own. It's combined with a main class through multiple inheritance:

            ```python
            class JsonMixin:
                def to_json(self):
                    import json
                    return json.dumps(self.__dict__)

            class Student(JsonMixin, Person): ...
            ```

            Mixins avoid deep chains: instead of a hierarchy for every combination of features, you mix in the abilities you need. Keep them stateless and put them **before** the main base class.

            💡 Interview tip: mention Django's class-based views; they're a well-known real-world use of mixins.
            """,
        ),
        iv(
            "intermediate",
            "What problems can deep inheritance hierarchies cause?",
            """
            - **Fragility**: a change in a top-level class can break many subclasses (the "fragile base class" problem).
            - **Hard to understand**: you must read every level to know what a class does.
            - **Tight coupling**: subclasses depend on their parents' internal details.
            - **Inflexibility**: behaviour is fixed at class design time and can't be swapped at run time.

            Prefer shallow hierarchies, composition (has-a) and small mixins.

            💡 Interview tip: naming the "fragile base class" problem signals real design experience.
            """,
        ),
        iv(
            "advanced",
            "How is the C3 linearisation computed?",
            """
            For `class D(B, C)`, the MRO is D followed by a **merge** of the parents' MROs plus the list of parents:

            `L[D] = D + merge(L[B], L[C], [B, C])`

            Merge rule: repeatedly take the first **head** of a list that doesn't appear in the **tail** of any other list, append it to the result and remove it everywhere. If no valid head exists, Python raises `TypeError: Cannot create a consistent method resolution order`.

            This guarantees that children precede parents, the declared base order is kept, and each class appears once.

            💡 Interview tip: mention the "inconsistent MRO" error; it proves you know the algorithm can fail.
            """,
        ),
        iv(
            "advanced",
            "What is cooperative multiple inheritance?",
            """
            It's a design where every class in a hierarchy calls `super()` and accepts extra keyword arguments, so that **all** classes in the MRO get their turn exactly once:

            ```python
            class Base:
                def __init__(self, **kwargs):
                    super().__init__(**kwargs)

            class Named(Base):
                def __init__(self, name, **kwargs):
                    self.name = name
                    super().__init__(**kwargs)
            ```

            Each class takes the arguments it needs and passes the rest along with `**kwargs`. Without this cooperation, some classes' `__init__` methods would be skipped or called twice.

            💡 Interview tip: mention `**kwargs` forwarding; it's the practical technique that makes the pattern work.
            """,
        ),
    ],
    [
        prob(
            "multi-chain-depth",
            "How deep is the chain?",
            "easy",
            """
            Write `chain_depth(cls)` that returns how many classes are in `cls`'s MRO, **not counting** `object`. Use `cls.__mro__`.

            **Example:** for `class A`, `class B(A)`, `class C(B)`, `chain_depth(C)` returns `3`. Because the tests can't pass classes as literals, `depth_for(levels)` builds a chain of `levels` classes and calls your function on the bottom one.
            """,
            "depth_for",
            '''
            def chain_depth(cls):
                """Return the number of classes in cls.__mro__ excluding object."""
                return 0


            def depth_for(levels):
                """Build a chain of `levels` classes and return chain_depth of the last."""
                cls = object
                for i in range(levels):
                    cls = type(f"L{i}", (cls,), {})
                return chain_depth(cls)
            ''',
            [
                ("(3,)", "3"),
                ("(1,)", "1"),
                ("(0,)", "0"),
                ("(5,)", "5"),
                ("(12,)", "12"),
            ],
            [
                "`cls.__mro__` is a tuple that always ends with `object`.",
                "Subtract one: `len(cls.__mro__) - 1`.",
            ],
            '''
            def chain_depth(cls):
                """Return the number of classes in cls.__mro__ excluding object."""
                return len(cls.__mro__) - 1     # object is always last


            def depth_for(levels):
                """Build a chain of `levels` classes and return chain_depth of the last."""
                cls = object
                for i in range(levels):
                    cls = type(f"L{i}", (cls,), {})
                return chain_depth(cls)
            ''',
        ),
        prob(
            "multi-manager-total",
            "Manager's total cost",
            "medium",
            """
            Complete the chain `Person → Employee → Manager`:

            - `Employee(name, salary)` has `yearly_cost()` returning `salary * 12`.
            - `Manager(name, salary, team_salaries)` overrides `yearly_cost()` to return its **own** yearly cost (reuse the parent with `super()`) plus 12 × the sum of `team_salaries`.

            `team_cost(name, salary, team)` creates a `Manager` and returns `yearly_cost()`.

            **Example:** `team_cost("Meera", 100000, [40000, 50000])` returns `2280000`.
            """,
            "team_cost",
            '''
            class Person:
                def __init__(self, name):
                    self.name = name


            class Employee(Person):
                def __init__(self, name, salary):
                    super().__init__(name)
                    self.salary = salary

                def yearly_cost(self):
                    return self.salary * 12


            class Manager(Employee):
                def __init__(self, name, salary, team_salaries):
                    """Pass name and salary up the chain, then store the team."""
                    pass

                def yearly_cost(self):
                    """Own yearly cost plus 12 x the team's monthly salaries."""
                    return 0


            def team_cost(name, salary, team):
                return Manager(name, salary, team).yearly_cost()
            ''',
            [
                ('("Meera", 100000, [40000, 50000])', "2280000"),
                ('("Dev", 50000, [])', "600000"),
                ('("Zero", 0, [0])', "0"),
                ('("Lata", 90000, [30000, 30000, 30000])', "2160000"),
                ('("Om", 1, [1, 1, 1, 1])', "60"),
            ],
            [
                "In `Manager.__init__`, call `super().__init__(name, salary)` and then save `self.team = team_salaries`.",
                "In `yearly_cost`, return `super().yearly_cost() + 12 * sum(self.team)`.",
            ],
            '''
            class Person:
                def __init__(self, name):
                    self.name = name


            class Employee(Person):
                def __init__(self, name, salary):
                    super().__init__(name)
                    self.salary = salary

                def yearly_cost(self):
                    return self.salary * 12


            class Manager(Employee):
                def __init__(self, name, salary, team_salaries):
                    """Pass name and salary up the chain, then store the team."""
                    super().__init__(name, salary)     # Employee -> Person
                    self.team = team_salaries

                def yearly_cost(self):
                    """Own yearly cost plus 12 x the team's monthly salaries."""
                    return super().yearly_cost() + 12 * sum(self.team)


            def team_cost(name, salary, team):
                return Manager(name, salary, team).yearly_cost()
            ''',
        ),
        prob(
            "multi-describe-chain",
            "Describe through every level",
            "hard",
            """
            Three classes form a chain `Base → Middle → Leaf`. Each class's `describe()` must return **its own label** followed by the parent's description, joined with `" > "`, by calling `super().describe()`. `Base.describe()` returns just `"Base"`.

            `describe_chain(level)` creates an object of the class at that level (0 = Base, 1 = Middle, 2 = Leaf) and returns `describe()`. Also return the MRO class names, as a tuple `(description, mro_names_without_object)`.

            **Example:** `describe_chain(2)` returns `("Leaf > Middle > Base", ["Leaf", "Middle", "Base"])`.
            """,
            "describe_chain",
            '''
            class Base:
                def describe(self):
                    return "Base"


            class Middle(Base):
                def describe(self):
                    """Return 'Middle > ' + the parent's description."""
                    return "Middle"


            class Leaf(Middle):
                def describe(self):
                    """Return 'Leaf > ' + the parent's description."""
                    return "Leaf"


            def describe_chain(level):
                cls = [Base, Middle, Leaf][level]
                names = [c.__name__ for c in cls.__mro__ if c is not object]
                return cls().describe(), names
            ''',
            [
                ("(2,)", "('Leaf > Middle > Base', ['Leaf', 'Middle', 'Base'])"),
                ("(1,)", "('Middle > Base', ['Middle', 'Base'])"),
                ("(0,)", "('Base', ['Base'])"),
                ("(-1,)", "('Leaf > Middle > Base', ['Leaf', 'Middle', 'Base'])"),
                ("(-2,)", "('Middle > Base', ['Middle', 'Base'])"),
            ],
            [
                "In `Middle.describe`, return `\"Middle > \" + super().describe()`.",
                "Do the same in `Leaf`; because `Middle` also calls `super()`, the text builds up through every level.",
            ],
            '''
            class Base:
                def describe(self):
                    return "Base"


            class Middle(Base):
                def describe(self):
                    """Return 'Middle > ' + the parent's description."""
                    return "Middle > " + super().describe()


            class Leaf(Middle):
                def describe(self):
                    """Return 'Leaf > ' + the parent's description."""
                    return "Leaf > " + super().describe()   # Middle then adds Base


            def describe_chain(level):
                cls = [Base, Middle, Leaf][level]
                names = [c.__name__ for c in cls.__mro__ if c is not object]
                return cls().describe(), names
            ''',
        ),
    ],
    [
        "Not sure which method version runs? Ask me to walk through the MRO for your class.",
        "Attributes missing at the bottom of a chain? I'll help you check every super() call.",
        "Confused between multilevel and multiple inheritance? Ask me for a quick comparison.",
        "Want to see how super() passes work up the chain? Paste your classes and I'll trace it.",
    ],
)
