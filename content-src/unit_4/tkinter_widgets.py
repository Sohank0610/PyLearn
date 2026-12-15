"""Unit IV, topic 22: Tkinter widgets (Frame, Button, Label, Entry)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic, window

TOPIC = topic(
    4,
    theory(
        """
        Widgets are the building blocks of every window: **Labels** show text, **Entries** take typed input, **Buttons** trigger actions and **Frames** group everything neatly. In this topic you'll combine them into three real mini-apps (a login form, a calculator and a temperature converter) and learn the golden rule of GUI code: keep the **logic** in plain functions the buttons call.
        """,
        [
            sec(
                "Label: showing text",
                """
                A `Label` displays text (or an image) that the user can't edit. Common options:

                - `text`: what to show
                - `font`: a tuple such as `("Arial", 14, "bold")`
                - `fg` and `bg`: text and background colour (`"navy"`, `"#FFDD55"`)
                - `width`, `anchor` (`"w"` for left-aligned) and `padx`/`pady`

                Change a label after creating it with `label.config(text="New text")`, which is how you show results and error messages. For text that updates often, bind a `tk.StringVar` with `textvariable=` and call `var.set(...)`.

                Labels are also used as **form captions** ("Username:") next to entry boxes.
                """,
                """
                title = tk.Label(root, text="PyLearn Login", font=("Arial", 16, "bold"), fg="white", bg="navy")
                title.pack(fill="x")
                status = tk.Label(root, text="")
                status.config(text="Welcome!", fg="green")
                """,
            ),
            sec(
                "Button: running a callback",
                """
                A `Button` runs a function when clicked: `tk.Button(root, text="Submit", command=submit)`. Remember to pass the function **name** without parentheses.

                The callback usually:

                1. **reads** input from entries (`entry.get()`),
                2. calls a **logic function** that does the real work (validate, calculate, convert),
                3. **shows** the result in a label with `config()`.

                Keeping step 2 in a separate, plain Python function is the key design habit. That function doesn't touch any widget, so it can be tested without opening a window (this topic's coding questions test exactly those functions). Buttons accept the same styling options as labels, plus `state="disabled"` to grey them out.
                """,
                """
                def convert_c_to_f(c):          # logic: no widgets, easy to test
                    return round(c * 9 / 5 + 32, 1)

                def on_convert():               # callback: read, compute, show
                    f = convert_c_to_f(float(entry.get()))
                    result.config(text=f"{f} F")

                tk.Button(root, text="Convert", command=on_convert).pack()
                """,
            ),
            sec(
                "Entry: reading, inserting and deleting text",
                """
                An `Entry` is a single-line text box. Its key methods:

                - `entry.get()` returns the typed text, **always as a string**, so convert with `int()` or `float()` for maths (and catch `ValueError` for bad input)
                - `entry.insert(index, text)` inserts text: `entry.insert(0, "Asha")` at the start, or `entry.insert("end", "7")` at the end
                - `entry.delete(first, last)` removes text: `entry.delete(0, "end")` clears the box

                Useful options: `width` (in characters) and `show="*"` to hide passwords. `entry.focus()` puts the cursor in the box so the user can type straight away, and `entry.bind("<Return>", ...)` lets Enter submit the form.
                """,
                """
                name = tk.Entry(root, width=25)
                name.insert(0, "Asha")            # pre-fill
                print(name.get())                 # 'Asha'
                name.delete(0, "end")             # clear
                password = tk.Entry(root, show="*")
                """,
            ),
            sec(
                "Frame: grouping and layout",
                """
                A `Frame` is an invisible (or bordered) container. You create widgets **inside** it by passing the frame as their parent: `tk.Button(keypad, text="7")`.

                Frames help in three ways:

                - **Organisation**: a form frame, a button-row frame and a status frame make the window easy to reason about.
                - **Mixing layout managers**: the window can `pack()` its frames while each frame uses `grid()` inside, which is allowed because they are different containers.
                - **Styling**: `tk.Frame(root, bd=2, relief="groove", padx=10, pady=10)` draws a border around a group.

                A calculator is a classic example: one frame for the display and one frame for a `grid()` of digit buttons.
                """,
                """
                form = tk.Frame(root, padx=10, pady=10)
                form.pack()
                tk.Label(form, text="Username").grid(row=0, column=0)
                tk.Entry(form).grid(row=0, column=1)

                buttons = tk.Frame(root)
                buttons.pack()
                tk.Button(buttons, text="Login").pack(side="left")
                """,
            ),
        ],
        [
            "`Label` shows text; change it later with `config(text=...)`.",
            "`Button(command=func)` runs `func` on click; pass the name, not `func()`.",
            "`Entry.get()` always returns a string; convert it before doing maths.",
            "`insert(0, text)` pre-fills an entry and `delete(0, \"end\")` clears it.",
            "`show=\"*\"` hides typed passwords.",
            "`Frame` groups widgets and lets different containers use different layout managers.",
            "Keep logic in plain functions the callbacks call, so it can be tested without a window.",
        ],
        [
            "Doing maths on `entry.get()` directly; it's a string, so `\"5\" + 3` fails.",
            "Not catching `ValueError` when the user types letters into a number box.",
            "Putting all the logic inside the callback, which makes it impossible to test.",
            "Forgetting to pass the frame as the parent, so the widget lands in the main window.",
            "Clearing an entry with `delete(0)`, which removes only the first character; use `delete(0, \"end\")`.",
        ],
    ),
    [
        ex(
            "Labels and buttons with colours",
            '''
            import tkinter as tk

            root = tk.Tk()
            root.title("Greeting Board")
            root.geometry("320x180")

            header = tk.Label(root, text="Diwali Greetings", font=("Arial", 16, "bold"), fg="white", bg="darkorange")
            header.pack(fill="x")
            message = tk.Label(root, text="Press a button", font=("Arial", 12))
            message.pack(pady=20)

            row = tk.Frame(root)
            row.pack()
            tk.Button(row, text="Hindi", command=lambda: message.config(text="Shubh Deepavali!")).pack(side="left", padx=5)
            tk.Button(row, text="English", command=lambda: message.config(text="Happy Diwali!")).pack(side="left", padx=5)

            root.mainloop()
            ''',
            """
            The header label uses `font`, `fg` and `bg` options, and `fill="x"` stretches it across the window. Each button's `command` is a small lambda that changes the message label with `config()`. The buttons sit side by side inside their own `Frame`.
            """,
            runnable=False,
            output="""
            Opens a "Greeting Board" window with an orange "Diwali Greetings" header, the text "Press a button", and "Hindi" and "English" buttons. Clicking them changes the text to "Shubh Deepavali!" or "Happy Diwali!".
            """,
            preview=window("Greeting Board", 320, 180,
                           ("label", "Diwali Greetings", 0, 0, 2),
                           ("label", "Press a button", 1, 0, 2),
                           ("button", "Hindi", 2, 0),
                           ("button", "English", 2, 1)),
        ),
        ex(
            "Login form with Entry",
            '''
            import tkinter as tk

            USERS = {"asha": "py123", "ravi": "learn2026"}

            def validate_login(user, pwd):
                return USERS.get(user.strip().lower()) == pwd

            def on_login():
                if validate_login(user_box.get(), pass_box.get()):
                    status.config(text="Login successful", fg="green")
                else:
                    status.config(text="Wrong username or password", fg="red")
                    pass_box.delete(0, "end")

            root = tk.Tk()
            root.title("PyLearn Login")
            tk.Label(root, text="Username").grid(row=0, column=0, padx=8, pady=6, sticky="w")
            user_box = tk.Entry(root, width=22)
            user_box.grid(row=0, column=1)
            tk.Label(root, text="Password").grid(row=1, column=0, padx=8, sticky="w")
            pass_box = tk.Entry(root, width=22, show="*")
            pass_box.grid(row=1, column=1)
            tk.Button(root, text="Login", command=on_login).grid(row=2, column=0, columnspan=2, pady=8)
            status = tk.Label(root, text="")
            status.grid(row=3, column=0, columnspan=2)
            root.mainloop()
            ''',
            """
            `validate_login` is pure logic: it gets two strings and returns True or False, so it can be tested without a window. The callback `on_login` reads both entries with `get()`, calls the logic, shows the result in the status label and clears the password box with `delete(0, "end")` on failure. `show="*"` hides the password as it's typed.
            """,
            runnable=False,
            output="""
            Opens a "PyLearn Login" window with Username and Password boxes (the password shows as stars) and a Login button. Entering asha / py123 shows "Login successful" in green; anything else shows "Wrong username or password" in red and clears the password box.
            """,
            preview=window("PyLearn Login", 300, 140,
                           ("label", "Username", 0, 0), ("entry", "", 0, 1),
                           ("label", "Password", 1, 0), ("entry", "******", 1, 1),
                           ("button", "Login", 2, 0, 2),
                           ("label", "Login successful", 3, 0, 2)),
        ),
        ex(
            "Simple calculator",
            '''
            import tkinter as tk

            def calculate(a, op, b):
                ops = {"+": a + b, "-": a - b, "*": a * b}
                if op == "/":
                    return "Cannot divide by zero" if b == 0 else round(a / b, 2)
                return ops[op]

            def on_click(op):
                try:
                    a, b = float(first.get()), float(second.get())
                except ValueError:
                    result.config(text="Enter two numbers")
                    return
                result.config(text=f"Result: {calculate(a, op, b)}")

            root = tk.Tk()
            root.title("Calculator")
            first, second = tk.Entry(root, width=10), tk.Entry(root, width=10)
            first.grid(row=0, column=0, columnspan=2, pady=6)
            second.grid(row=0, column=2, columnspan=2)
            for col, op in enumerate("+-*/"):
                tk.Button(root, text=op, width=4, command=lambda op=op: on_click(op)).grid(row=1, column=col)
            result = tk.Label(root, text="Result: ")
            result.grid(row=2, column=0, columnspan=4, pady=6)
            root.mainloop()
            ''',
            """
            `calculate` does the arithmetic and handles division by zero. Each operator button is created in a loop and passes its own symbol to `on_click` through `lambda op=op:` (the default argument captures the current symbol). `on_click` converts both entries with `float()` and catches `ValueError` when the input isn't a number.
            """,
            runnable=False,
            output="""
            Opens a "Calculator" window with two number boxes, four operator buttons (+ - * /) and a result line. Entering 12 and 5 then clicking * shows "Result: 60.0"; dividing by 0 shows "Result: Cannot divide by zero"; letters show "Enter two numbers".
            """,
            preview=window("Calculator", 260, 120,
                           ("entry", "12", 0, 0, 2), ("entry", "5", 0, 2, 2),
                           ("button", "+", 1, 0), ("button", "-", 1, 1), ("button", "*", 1, 2), ("button", "/", 1, 3),
                           ("label", "Result: 60.0", 2, 0, 4)),
        ),
        ex(
            "Temperature converter",
            '''
            import tkinter as tk

            def convert_c_to_f(celsius):
                return round(celsius * 9 / 5 + 32, 1)

            def on_convert(event=None):
                try:
                    c = float(entry.get())
                except ValueError:
                    output.config(text="Please type a number", fg="red")
                    return
                output.config(text=f"{c} C = {convert_c_to_f(c)} F", fg="black")

            root = tk.Tk()
            root.title("Temperature Converter")
            frame = tk.Frame(root, padx=12, pady=12)
            frame.pack()
            tk.Label(frame, text="Celsius:").grid(row=0, column=0)
            entry = tk.Entry(frame, width=10)
            entry.grid(row=0, column=1, padx=5)
            entry.insert(0, "37")
            entry.bind("<Return>", on_convert)       # Enter key also converts
            tk.Button(frame, text="Convert", command=on_convert).grid(row=0, column=2)
            output = tk.Label(frame, text="")
            output.grid(row=1, column=0, columnspan=3, pady=8)
            root.mainloop()
            ''',
            """
            The converter's logic lives in `convert_c_to_f`. The entry is pre-filled with `insert(0, "37")`, and both the button and the Enter key (`bind("<Return>", ...)`) call `on_convert`. That's why it takes an optional `event` argument: `bind` passes one and `command` doesn't.
            """,
            runnable=False,
            output="""
            Opens a "Temperature Converter" window with a Celsius box pre-filled with 37 and a Convert button. Clicking Convert (or pressing Enter) shows "37.0 C = 98.6 F"; typing letters shows "Please type a number" in red.
            """,
            preview=window("Temperature Converter", 300, 110,
                           ("label", "Celsius:", 0, 0), ("entry", "37", 0, 1), ("button", "Convert", 0, 2),
                           ("label", "37.0 C = 98.6 F", 1, 0, 3)),
        ),
    ],
    [
        mcq(
            "What type of value does `entry.get()` return?",
            ["Always a string", "An int if the user typed digits", "A float", "Whatever type was inserted"],
            "Always a string",
            "Entry text is always a `str`. Convert it with `int()` or `float()` before doing arithmetic.",
        ),
        mcq(
            "Which call clears all the text in an Entry?",
            ['entry.delete(0, "end")', "entry.delete(0)", "entry.clear()", 'entry.insert(0, "")'],
            'entry.delete(0, "end")',
            "`delete(first, last)` removes the range; `delete(0)` alone removes only the first character.",
        ),
        mcq(
            "Which Entry option hides a password as it's typed?",
            ['show="*"', 'hide=True', 'password=True', 'mask="*"'],
            'show="*"',
            "`show` sets the character displayed instead of each typed character.",
        ),
        mcq(
            "Why keep calculations in a separate function instead of inside the button callback?",
            [
                "So the logic can be tested and reused without opening a window",
                "Tkinter doesn't allow maths in callbacks",
                "It makes the window open faster",
                "Callbacks can't call other functions",
            ],
            "So the logic can be tested and reused without opening a window",
            "A pure function such as `convert_c_to_f(c)` has no widgets, so tests (and other programs) can call it directly.",
        ),
        out(
            "This is the logic a login button would call. What is printed?",
            '''
            USERS = {"asha": "py123"}
            def validate_login(user, pwd):
                return USERS.get(user.strip().lower()) == pwd
            print(validate_login(" Asha ", "py123"), validate_login("asha", "PY123"))
            ''',
            "The username is cleaned with `strip().lower()`, so \" Asha \" matches. Passwords are compared exactly, so the uppercase one fails.",
        ),
        out(
            "Entry text is a string. What does this print?",
            '''
            typed = "25"
            print(typed * 2, int(typed) * 2)
            ''',
            "Multiplying a string repeats it (`2525`), while converting it with `int()` first gives real arithmetic (50).",
        ),
        out(
            "Simulating an Entry with a list of characters: what is left after these edits?",
            '''
            text = list("Ravi")
            text.insert(0, "Mr ")
            del text[0:3]
            text.append("!")
            print("".join(text))
            ''',
            "Inserting at 0 and then deleting positions 0-2 removes the \"Mr \" again, so only `Ravi!` remains after appending `!`.",
        ),
        fill(
            "Fill in the method that reads what the user typed.",
            '''
            import tkinter as tk
            root = tk.Tk()
            name = tk.Entry(root)
            name.pack()
            def greet():
                print("Hello", name.____())
            ''',
            "get",
            "`entry.get()` returns the current text in the box as a string.",
            runs=False,
        ),
        fill(
            "Fill in the method that updates a label's text after it has been created.",
            '''
            import tkinter as tk
            root = tk.Tk()
            status = tk.Label(root, text="")
            status.pack()
            status.____(text="Saved!")
            ''',
            "config",
            "`config()` (also spelled `configure()`) changes widget options such as `text` and `fg` at any time.",
            runs=False,
        ),
        fill(
            "Fill in the widget that groups the two buttons into one row.",
            '''
            import tkinter as tk
            root = tk.Tk()
            row = tk.____(root)
            row.pack()
            tk.Button(row, text="OK").pack(side="left")
            tk.Button(row, text="Cancel").pack(side="left")
            ''',
            "Frame",
            "A `Frame` is a container; widgets created with it as their parent are laid out inside it.",
            runs=False,
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between a Label and an Entry?",
            """
            - A **Label** displays text or an image that the user **can't edit**. It's used for captions, titles and results.
            - An **Entry** is a single-line **input box** the user types into. Read it with `get()`, change it with `insert()` and `delete()`.

            For multi-line input, use the `Text` widget instead. Both Label and Entry can be bound to a `StringVar` for automatic updates.

            💡 Interview tip: mention `Text` for multi-line input; it shows you know the wider widget set.
            """,
        ),
        iv(
            "basic",
            "How do you read and validate a number typed into an Entry?",
            """
            `entry.get()` returns a string, so convert it inside a `try` block:

            ```python
            def on_submit():
                try:
                    marks = int(marks_box.get())
                except ValueError:
                    status.config(text="Marks must be a whole number")
                    return
                if not 0 <= marks <= 100:
                    status.config(text="Marks must be 0-100")
                    return
                save(marks)
            ```

            Show a friendly message instead of letting the program crash.

            💡 Interview tip: validate type first, then range; describing both shows careful thinking.
            """,
        ),
        iv(
            "basic",
            "What does a Frame do?",
            """
            A **Frame** is a container widget used to **group** other widgets. Benefits:

            - organises complex windows into logical sections
            - each frame can use its own geometry manager (pack outside, grid inside)
            - can add borders and padding (`bd`, `relief`, `padx`)
            - makes it easy to show, hide or swap whole sections (multi-screen apps)

            `LabelFrame` is a variant that draws a titled border.

            💡 Interview tip: the "pack outside, grid inside" pattern answers the follow-up about mixing managers.
            """,
        ),
        iv(
            "basic",
            "How do you change a widget's appearance or text after creating it?",
            """
            Use `config()` (or its alias `configure()`):

            ```python
            status.config(text="Saved", fg="green")
            button.config(state="disabled")
            ```

            You can also read options with `widget["text"]` or `widget.cget("text")`. For values that change often, bind a `StringVar` and call `var.set(...)`.

            💡 Interview tip: mention disabling a button during processing to prevent double-submits; it's a real UX concern.
            """,
        ),
        iv(
            "intermediate",
            "How do you make the Enter key submit a form?",
            """
            Bind the `<Return>` event on the entry (or the whole window) to the same function the button uses:

            ```python
            def submit(event=None):
                ...
            entry.bind("<Return>", submit)
            tk.Button(root, text="Submit", command=submit)
            ```

            `bind` passes an event object, while `command` passes nothing, so give the function an optional `event=None` parameter so it works for both.

            💡 Interview tip: the `event=None` detail is the part interviewers look for.
            """,
        ),
        iv(
            "intermediate",
            "How would you build a calculator keypad without writing each button by hand?",
            """
            Loop over the labels and compute grid positions:

            ```python
            keys = "789/456*123-0.=+"
            for i, key in enumerate(keys):
                tk.Button(pad, text=key, width=4,
                          command=lambda k=key: press(k)).grid(row=i // 4, column=i % 4)
            ```

            `divmod(i, 4)` gives the row and column, and `lambda k=key:` captures each key's own value. Evaluate expressions with your own parser rather than `eval()`, which can run arbitrary code.

            💡 Interview tip: warning against `eval()` for calculators shows security awareness.
            """,
        ),
        iv(
            "intermediate",
            "Why should GUI logic be separated from widget code?",
            """
            - **Testability**: pure functions such as `validate_login(user, pwd)` can be unit-tested without a display.
            - **Reuse**: the same logic can power a web page, a CLI or an API.
            - **Readability**: callbacks become short "read input, call logic, show output" functions.
            - **Maintainability**: you can redesign the UI without touching the business rules.

            This is the core idea behind MVC/MVP architectures.

            💡 Interview tip: name MVC; connecting a small Tkinter habit to a big architecture pattern impresses.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `insert(0, text)` and `insert(\"end\", text)` on an Entry?",
            """
            The first argument is the **index** where the text is inserted:

            - `insert(0, "Mr ")` puts it at the **beginning**
            - `insert("end", "!")` appends it at the **end**
            - `insert(3, "-")` inserts after the third character

            `"insert"` means the current cursor position. `delete(first, last)` uses the same indexes, so `delete(0, "end")` clears everything.

            💡 Interview tip: mentioning the `"insert"` index (cursor position) shows hands-on familiarity.
            """,
        ),
        iv(
            "advanced",
            "How do you validate Entry input as the user types?",
            """
            Use the `validate` and `validatecommand` options with a registered callback:

            ```python
            def only_digits(proposed):
                return proposed.isdigit() or proposed == ""

            vcmd = (root.register(only_digits), "%P")
            tk.Entry(root, validate="key", validatecommand=vcmd)
            ```

            `%P` passes the text the entry **would** contain after the keystroke; returning False rejects it. This is how you build a phone-number or PIN box that only accepts digits.

            💡 Interview tip: knowing `%P` and `root.register` is a strong signal of real Tkinter experience.
            """,
        ),
        iv(
            "advanced",
            "What is ttk and why use it?",
            """
            `tkinter.ttk` provides **themed widgets** (`ttk.Button`, `ttk.Entry`, `ttk.Combobox`, `ttk.Treeview`, `ttk.Progressbar`) that look native on each operating system. Styling is done through `ttk.Style` instead of per-widget colours:

            ```python
            from tkinter import ttk
            style = ttk.Style()
            style.configure("Big.TButton", font=("Arial", 14))
            ttk.Button(root, text="Save", style="Big.TButton")
            ```

            It also adds widgets classic Tk lacks, such as `Combobox` and `Treeview` (tables).

            💡 Interview tip: `Treeview` for tabular data is a practical example that stands out.
            """,
        ),
    ],
    [
        prob(
            "tkw-validate-login",
            "Validate a login",
            "easy",
            """
            This is the function your Login button's command would call. Write `validate_login(user, pwd)` that returns `True` only if the username (ignoring surrounding spaces and case) is `"asha"` with password `"py123"`, or `"ravi"` with password `"learn2026"`. Passwords are case-sensitive.

            **Example:** `validate_login(" Asha ", "py123")` returns `True`.
            """,
            "validate_login",
            '''
            USERS = {"asha": "py123", "ravi": "learn2026"}


            def validate_login(user, pwd):
                """Return True if the username/password pair is valid."""
                return user in USERS
            ''',
            [
                ('(" Asha ", "py123")', "True"),
                ('("ravi", "wrong")', "False"),
                ('("", "")', "False"),
                ('("RAVI", "learn2026")', "True"),
                ('("asha", "PY123")', "False"),
            ],
            [
                "Clean the username with `user.strip().lower()` before looking it up.",
                "`USERS.get(clean_user) == pwd` is False for unknown users, because `get` returns None.",
            ],
            '''
            USERS = {"asha": "py123", "ravi": "learn2026"}


            def validate_login(user, pwd):
                """Return True if the username/password pair is valid."""
                clean = user.strip().lower()          # " Asha " -> "asha"
                return USERS.get(clean) == pwd        # unknown user -> None != pwd
            ''',
        ),
        prob(
            "tkw-convert-temperature",
            "Temperature converter logic",
            "medium",
            """
            This is the function the converter's Convert button calls with the text from the Entry. Write `convert_text(text, to_unit)` where `to_unit` is `"F"` or `"C"`:

            - convert from the other unit: `F = C × 9/5 + 32`, `C = (F - 32) × 5/9`
            - return the result formatted as `"<value> <unit>"` with 1 decimal place, such as `"98.6 F"`
            - if `text` isn't a number, return `"Please type a number"`

            **Example:** `convert_text("37", "F")` returns `"98.6 F"`.
            """,
            "convert_text",
            '''
            def convert_text(text, to_unit):
                """Convert the number in text to to_unit ('F' or 'C') and format it."""
                return text
            ''',
            [
                ('("37", "F")', "'98.6 F'"),
                ('("212", "C")', "'100.0 C'"),
                ('("abc", "F")', "'Please type a number'"),
                ('(" -40 ", "C")', "'-40.0 C'"),
                ('("0", "F")', "'32.0 F'"),
            ],
            [
                "Wrap `value = float(text)` in `try`/`except ValueError`; `float()` ignores surrounding spaces.",
                "Format with an f-string: `f\"{result:.1f} {to_unit}\"`.",
            ],
            '''
            def convert_text(text, to_unit):
                """Convert the number in text to to_unit ('F' or 'C') and format it."""
                try:
                    value = float(text)              # Entry text is always a string
                except ValueError:
                    return "Please type a number"
                if to_unit == "F":
                    result = value * 9 / 5 + 32
                else:
                    result = (value - 32) * 5 / 9
                return f"{result:.1f} {to_unit}"
            ''',
        ),
        prob(
            "tkw-calculator-text",
            "Calculator display logic",
            "hard",
            """
            A calculator's "=" button reads the display text, such as `"12 * 5"`, and shows the answer. Write `calculate_text(text)` that:

            - splits the text into exactly three parts: number, operator (`+ - * /`), number
            - returns the result as a string; whole-number results have no decimal point (`"60"`), others are rounded to 2 places (`"3.33"`)
            - returns `"Cannot divide by zero"` for division by zero, and `"Error"` for anything malformed (wrong number of parts, unknown operator, non-numbers)

            Don't use `eval()`: it would run any code typed into the box.

            **Example:** `calculate_text("12 * 5")` returns `"60"`; `calculate_text("10 / 3")` returns `"3.33"`.
            """,
            "calculate_text",
            '''
            def calculate_text(text):
                """Evaluate 'a op b' safely and return the display text."""
                return "Error"
            ''',
            [
                ('("12 * 5",)', "'60'"),
                ('("10 / 3",)', "'3.33'"),
                ('("7 / 0",)', "'Cannot divide by zero'"),
                ('("2 ^ 3",)', "'Error'"),
                ('("1.5 + 2.5",)', "'4'"),
            ],
            [
                "`text.split()` should give 3 parts; convert the outer two with `float()` inside `try`.",
                "After computing, use `result.is_integer()` to decide between `str(int(result))` and `str(round(result, 2))`.",
            ],
            '''
            def calculate_text(text):
                """Evaluate 'a op b' safely and return the display text."""
                parts = text.split()
                if len(parts) != 3:
                    return "Error"
                a_text, op, b_text = parts
                try:
                    a, b = float(a_text), float(b_text)
                except ValueError:
                    return "Error"
                if op == "+":
                    result = a + b
                elif op == "-":
                    result = a - b
                elif op == "*":
                    result = a * b
                elif op == "/":
                    if b == 0:
                        return "Cannot divide by zero"
                    result = a / b
                else:
                    return "Error"                       # unknown operator
                return str(int(result)) if result.is_integer() else str(round(result, 2))
            ''',
        ),
    ],
    [
        "Getting a TypeError adding numbers from an Entry? Ask me what type `get()` returns.",
        "Want Enter to submit your form? I can hint at `bind(\"<Return>\", ...)`.",
        "Is your callback getting long? Ask me how to pull the logic into a testable function.",
        "Building a calculator? Ask me why `eval()` is risky and what to do instead.",
    ],
)
