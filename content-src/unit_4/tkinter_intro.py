"""Unit IV, topic 21: GUI introduction and Tkinter programming."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic, window

TOPIC = topic(
    4,
    theory(
        """
        A **GUI** (graphical user interface) lets people use a program with windows, buttons and text boxes instead of typing commands. Python ships with **Tkinter**, a GUI toolkit that works on Windows, macOS and Linux with nothing extra to install. In this topic you'll open your first window, learn how event-driven programs work, and arrange widgets with `pack`, `grid` and `place`.
        """,
        [
            sec(
                "What is a GUI and event-driven programming?",
                """
                The programs you've written so far run **top to bottom** and finish. A GUI program is different: it shows a window and then **waits** for the user. Nothing happens until an **event** occurs: a button click, a key press, the mouse moving or the window being closed.

                For each event you care about, you write a **callback** function, and Tkinter calls it when that event happens. This style is called **event-driven programming**. The waiting is done by the **event loop**, `mainloop()`, which runs until the window is closed.

                Everyday apps such as calculators, billing software at a shop counter and railway ticket kiosks all work this way: draw the screen, wait for input, react, wait again.
                """,
                """
                # sequential program        # event-driven program
                read input                  build the window
                compute                     register callbacks
                print result                mainloop()  -> wait for events
                (end)                       callback runs when a button is clicked
                """,
                """
                flowchart TD
                    A[Create window and widgets] --> B[Start mainloop]
                    B --> C{Event happened?}
                    C -- Button click --> D[Run the callback]
                    D --> C
                    C -- Window closed --> E[Program ends]
                """,
            ),
            sec(
                "Your first window: Tk(), title, geometry, mainloop",
                """
                Every Tkinter program follows the same skeleton:

                1. `import tkinter as tk`
                2. `root = tk.Tk()` creates the **main window** (often called the root).
                3. `root.title("...")` sets the text in the title bar.
                4. `root.geometry("400x300")` sets the size as width x height in pixels. Add `+x+y` to position it on the screen: `"400x300+100+50"`.
                5. Create widgets and place them in the window.
                6. `root.mainloop()` starts the event loop. Code after this line runs only after the window is closed.

                Forgetting `mainloop()` is the most common beginner mistake: the window flashes and disappears (or never appears), because the program reaches its end immediately.
                """,
                """
                import tkinter as tk

                root = tk.Tk()
                root.title("My First Window")
                root.geometry("400x300")
                root.mainloop()
                """,
            ),
            sec(
                "Widgets and the widget -> geometry manager flow",
                """
                A **widget** is any element on screen: `Label` (text), `Button`, `Entry` (single-line input), `Frame` (a container), `Text`, `Checkbutton`, `Listbox` and more.

                Showing a widget always takes **two steps**:

                1. **Create** it, passing its parent window first: `label = tk.Label(root, text="Hello")`.
                2. **Place** it with a geometry manager: `label.pack()`.

                A widget that is created but never placed is **invisible**. Options such as `text`, `font`, `fg` (text colour), `bg` (background), `width` and `padx` control how a widget looks, and you can change them later with `widget.config(text="New")`.

                Callbacks connect widgets to your code: `tk.Button(root, text="Go", command=on_click)` calls `on_click()` when clicked. Pass the function's **name**, without parentheses.
                """,
                """
                label = tk.Label(root, text="Namaste!", font=("Arial", 16), fg="navy")
                label.pack()                      # step 2: place it

                def on_click():
                    label.config(text="Clicked!")

                tk.Button(root, text="Click me", command=on_click).pack()
                """,
            ),
            sec(
                "pack vs grid vs place",
                """
                Tkinter has three **geometry managers** that decide where widgets go:

                | Manager | How it works | Best for |
                |---|---|---|
                | `pack()` | stacks widgets top to bottom (or side by side with `side="left"`) | simple vertical or horizontal layouts |
                | `grid()` | puts widgets in rows and columns: `grid(row=0, column=1)` | forms, calculators, tables |
                | `place()` | exact pixel position: `place(x=20, y=40)` | rare cases such as overlays |

                Useful options: `padx`/`pady` add space, `sticky="w"` aligns a grid cell to the left, and `columnspan=2` lets a widget span two columns.

                **Never mix `pack` and `grid` in the same container**; Tkinter can freeze trying to satisfy both. Use separate `Frame`s if parts of the window need different managers.
                """,
                """
                tk.Label(root, text="Name").grid(row=0, column=0, sticky="w")
                tk.Entry(root).grid(row=0, column=1)
                tk.Button(root, text="Save").grid(row=1, column=0, columnspan=2)
                """,
            ),
        ],
        [
            "A GUI program builds a window, then waits for events in `mainloop()`.",
            "Event-driven programming: callbacks run when events (clicks, keys) happen.",
            "`tk.Tk()` creates the main window; `title()` and `geometry(\"WxH\")` configure it.",
            "Showing a widget takes two steps: create it with a parent, then place it.",
            "`command=func` (no parentheses) connects a button to a callback.",
            "`pack` stacks, `grid` uses rows and columns, `place` uses exact positions.",
            "Never mix `pack` and `grid` in the same container.",
        ],
        [
            "Forgetting `root.mainloop()`, so the window closes immediately or never appears.",
            "Creating a widget but never calling `pack()`, `grid()` or `place()`, so it stays invisible.",
            "Writing `command=on_click()`, which calls the function once at start-up instead of on click.",
            "Mixing `pack` and `grid` inside the same window or frame.",
            "Naming your file `tkinter.py`, which hides the real module.",
        ],
    ),
    [
        ex(
            "Your first window",
            '''
            import tkinter as tk

            root = tk.Tk()                      # the main window
            root.title("PyLearn - First Window")
            root.geometry("360x200")            # width x height

            welcome = tk.Label(root, text="Namaste, Tkinter!", font=("Arial", 18))
            welcome.pack(pady=30)               # create, then place

            tk.Label(root, text="Close this window to end the program.").pack()

            root.mainloop()                     # wait for events until closed
            ''',
            """
            `tk.Tk()` creates the window, `title()` and `geometry()` set its title bar and size, and each `Label` is created and then placed with `pack()`. `mainloop()` keeps the window open and responsive until you close it.
            """,
            runnable=False,
            output="""
            Opens a 360 x 200 window titled "PyLearn - First Window" showing "Namaste, Tkinter!" in large text with a smaller hint below it. The program ends when you close the window.
            """,
            preview=window("PyLearn - First Window", 360, 200,
                           ("label", "Namaste, Tkinter!", 0, 0),
                           ("label", "Close this window to end the program.", 1, 0)),
        ),
        ex(
            "Events: a click counter",
            '''
            import tkinter as tk

            root = tk.Tk()
            root.title("Click Counter")
            root.geometry("300x180")

            count = 0
            label = tk.Label(root, text="Clicks: 0", font=("Arial", 16))
            label.pack(pady=20)

            def on_click():                     # the callback
                global count
                count += 1
                label.config(text=f"Clicks: {count}")

            tk.Button(root, text="Click me", command=on_click).pack()
            root.mainloop()
            ''',
            """
            `command=on_click` registers the callback without calling it. Each click makes Tkinter run `on_click()`, which updates the counter and changes the label's text with `config()`. The program never loops itself; `mainloop()` waits and dispatches the events.
            """,
            runnable=False,
            output="""
            Opens a "Click Counter" window with the text "Clicks: 0" and a "Click me" button. Each click increases the number shown: Clicks: 1, Clicks: 2, ...
            """,
            preview=window("Click Counter", 300, 180,
                           ("label", "Clicks: 0", 0, 0),
                           ("button", "Click me", 1, 0)),
        ),
        ex(
            "pack: stacking widgets",
            '''
            import tkinter as tk

            root = tk.Tk()
            root.title("pack() demo")
            root.geometry("320x220")

            tk.Label(root, text="Top", bg="lightblue", width=20).pack(pady=5)
            tk.Label(root, text="Middle", bg="lightgreen", width=20).pack(pady=5)

            bottom = tk.Frame(root)
            bottom.pack(pady=10)
            tk.Button(bottom, text="Left").pack(side="left", padx=5)
            tk.Button(bottom, text="Right").pack(side="left", padx=5)

            root.mainloop()
            ''',
            """
            By default `pack()` stacks widgets from top to bottom in the order they're packed. The two buttons live in their own `Frame` and use `side="left"`, so they sit next to each other. `pady` and `padx` add breathing space around widgets.
            """,
            runnable=False,
            output="""
            Opens a "pack() demo" window with a blue "Top" label, a green "Middle" label below it, and a row with "Left" and "Right" buttons side by side at the bottom.
            """,
            preview=window("pack() demo", 320, 220,
                           ("label", "Top", 0, 0, 2),
                           ("label", "Middle", 1, 0, 2),
                           ("button", "Left", 2, 0),
                           ("button", "Right", 2, 1)),
        ),
        ex(
            "grid: a registration form layout",
            '''
            import tkinter as tk

            root = tk.Tk()
            root.title("Student Registration")
            root.geometry("340x170")

            fields = ["Name", "Roll No", "Course"]
            for row, field in enumerate(fields):
                tk.Label(root, text=field).grid(row=row, column=0, sticky="w", padx=10, pady=5)
                tk.Entry(root, width=25).grid(row=row, column=1, pady=5)

            tk.Button(root, text="Register").grid(row=3, column=0, columnspan=2, pady=10)

            root.mainloop()
            ''',
            """
            `grid()` places widgets in rows and columns, which is perfect for forms. A loop creates one row per field: a label in column 0 (aligned left with `sticky="w"`) and an entry box in column 1. The button spans both columns with `columnspan=2`.
            """,
            runnable=False,
            output="""
            Opens a "Student Registration" window with three labelled input boxes (Name, Roll No, Course) in a neat two-column grid, and a "Register" button centred below them.
            """,
            preview=window("Student Registration", 340, 170,
                           ("label", "Name", 0, 0), ("entry", "", 0, 1),
                           ("label", "Roll No", 1, 0), ("entry", "", 1, 1),
                           ("label", "Course", 2, 0), ("entry", "", 2, 1),
                           ("button", "Register", 3, 0, 2)),
        ),
    ],
    [
        mcq(
            "What does `root.mainloop()` do?",
            ["Starts the event loop that keeps the window open and handles events", "Creates the main window", "Closes the window", "Draws all widgets once and exits"],
            "Starts the event loop that keeps the window open and handles events",
            "`mainloop()` waits for events such as clicks and dispatches them to callbacks until the window is closed.",
        ),
        mcq(
            "Which geometry manager places widgets in rows and columns?",
            ["grid()", "pack()", "place()", "frame()"],
            "grid()",
            "`grid(row=..., column=...)` arranges widgets in a table-like layout, ideal for forms and calculators.",
        ),
        mcq(
            "Why is `command=save()` wrong for a Button?",
            [
                "It calls save() immediately and passes its result, not the function",
                "Buttons can't have commands",
                "It should be command='save'",
                "save must be a class",
            ],
            "It calls save() immediately and passes its result, not the function",
            "The parentheses run the function while the window is being built. Pass the function itself: `command=save`.",
        ),
        mcq(
            "You created `tk.Label(root, text=\"Hi\")` but nothing appears. What is missing?",
            ["A geometry manager call such as .pack()", "root.title()", "A font", "import os"],
            "A geometry manager call such as .pack()",
            "Widgets are invisible until they are placed with `pack()`, `grid()` or `place()`.",
        ),
        out(
            "Tkinter calls callbacks for you. This plain-Python version imitates three button clicks. What is printed?",
            '''
            clicks = []
            def on_click(name):
                clicks.append(name)
            for button in ["Save", "Save", "Exit"]:
                on_click(button)
            print(len(clicks), clicks[-1])
            ''',
            "Each simulated event calls the callback once, so there are 3 recorded clicks and the last one was `Exit`.",
        ),
        out(
            "A geometry string has the form `WIDTHxHEIGHT+X+Y`. What does this print?",
            '''
            geometry = "400x300+120+80"
            size, x, y = geometry.split("+")
            width, height = size.split("x")
            print(int(width) * int(height), int(x) + int(y))
            ''',
            "The window is 400 x 300 = 120000 pixels in area, positioned at x=120, y=80, so x + y is 200.",
        ),
        out(
            "This builds the (row, column) positions a 2-column grid form would use. What is printed?",
            '''
            fields = ["Name", "Roll", "City"]
            cells = [(i, 0) for i in range(len(fields))] + [(i, 1) for i in range(len(fields))]
            print(cells[:2], cells[-1])
            ''',
            "Labels go in column 0 on rows 0-2 and entries in column 1, so the list starts with (0, 0), (1, 0) and ends with (2, 1).",
        ),
        fill(
            "Fill in the method that sets the window size to 400 by 300 pixels.",
            '''
            import tkinter as tk
            root = tk.Tk()
            root.____("400x300")
            root.mainloop()
            ''',
            "geometry",
            "`geometry(\"WIDTHxHEIGHT\")` sets the size of the window in pixels.",
            runs=False,
        ),
        fill(
            "Fill in the method that places the label using the simplest stacking manager.",
            '''
            import tkinter as tk
            root = tk.Tk()
            tk.Label(root, text="Hello").____()
            root.mainloop()
            ''',
            "pack",
            "`pack()` stacks widgets one below another, which is the quickest way to make a widget visible.",
            runs=False,
        ),
        fill(
            "Fill in the option that connects the button to the function `greet`.",
            '''
            import tkinter as tk
            root = tk.Tk()
            def greet():
                print("Namaste!")
            tk.Button(root, text="Greet", ____=greet).pack()
            root.mainloop()
            ''',
            "command",
            "The `command` option takes a function (without parentheses) that Tkinter calls when the button is clicked.",
            runs=False,
        ),
    ],
    [
        iv(
            "basic",
            "What is Tkinter?",
            """
            **Tkinter** is Python's standard GUI library. It's a wrapper around the **Tk** toolkit, comes bundled with Python on Windows and macOS (on Linux it may need `sudo apt install python3-tk`), and works on all major platforms. It provides windows, widgets (labels, buttons, entries, frames, menus, canvases) and geometry managers.

            It's ideal for small desktop tools, college projects and prototypes. For complex, modern-looking apps, developers often use PyQt/PySide, Kivy or a web front end.

            💡 Interview tip: mention `ttk` (themed widgets) for a more native look; it shows you know beyond the basics.
            """,
        ),
        iv(
            "basic",
            "What is event-driven programming?",
            """
            In **event-driven programming**, the flow of the program is decided by **events** (clicks, key presses, timers, network messages) rather than a fixed top-to-bottom sequence. The program sets up **handlers (callbacks)** and then runs an **event loop** that waits for events and calls the matching handler.

            In Tkinter, `mainloop()` is the event loop and `command=` or `bind()` register handlers. GUIs, web servers and games all use this model.

            💡 Interview tip: contrast it with sequential programs in one sentence; it makes the concept crisp.
            """,
        ),
        iv(
            "basic",
            "What is the role of `mainloop()`?",
            """
            `mainloop()` starts Tkinter's **event loop**. It keeps the window on screen, redraws it when needed, listens for user events and calls the registered callbacks. It **blocks**: code written after it runs only after the window is closed.

            Without it, the script reaches its end and the window disappears immediately. Long-running work inside a callback freezes the loop, so the window stops responding.

            💡 Interview tip: mentioning that blocking callbacks freeze the UI shows practical experience.
            """,
        ),
        iv(
            "basic",
            "What are the three geometry managers in Tkinter?",
            """
            - **pack**: stacks widgets vertically or horizontally (`side="left"`), with padding and fill options. Quick for simple layouts.
            - **grid**: places widgets in a table of rows and columns (`row`, `column`, `sticky`, `columnspan`). Best for forms.
            - **place**: absolute positioning with `x`, `y` (or relative `relx`, `rely`). Rarely needed and hard to keep responsive.

            Don't mix `pack` and `grid` in the same container; use frames to combine them.

            💡 Interview tip: say *why* not to mix them (they fight over sizing and can hang the app); it's a common follow-up.
            """,
        ),
        iv(
            "intermediate",
            "How do you pass arguments to a button's callback?",
            """
            `command` takes a function with no arguments, so wrap the call in a **lambda** (or use `functools.partial`):

            ```python
            def add_digit(d):
                display.insert("end", d)

            for d in "123":
                tk.Button(root, text=d, command=lambda d=d: add_digit(d)).pack()
            ```

            The default argument `d=d` captures the **current** value in each loop iteration. Without it, every button would use the last value of `d` (late binding).

            💡 Interview tip: explaining the `d=d` late-binding trick is what separates good answers from average ones.
            """,
        ),
        iv(
            "intermediate",
            "What is the difference between `command=` and `bind()`?",
            """
            - `command=` is a widget option for its **main action** (a button click, a checkbutton toggle). The callback takes no arguments.
            - `widget.bind("<Event>", handler)` attaches a handler to **any event**: keys (`"<Return>"`), mouse (`"<Button-1>"`, `"<Enter>"`), focus and more. The handler receives an **event object** with details such as `event.x` and `event.keysym`.

            ```python
            entry.bind("<Return>", lambda event: submit())
            ```

            💡 Interview tip: the "press Enter to submit" example with `bind` is practical and memorable.
            """,
        ),
        iv(
            "intermediate",
            "Why does a Tkinter window freeze during a long task, and how do you fix it?",
            """
            Callbacks run **on the same thread** as the event loop. While a callback is busy (downloading a file, a long calculation), `mainloop()` can't process redraws or clicks, so the window shows "Not responding".

            Fixes:
            - split work into small steps scheduled with `root.after(ms, func)`
            - run the heavy work in a **background thread** and send results back to the GUI thread (via `after` or a `queue`), because Tkinter widgets must only be touched from the main thread.

            💡 Interview tip: stating "only the main thread may update widgets" shows real GUI experience.
            """,
        ),
        iv(
            "intermediate",
            "What is `root.after()` used for?",
            """
            `root.after(ms, func, *args)` schedules `func` to run once after `ms` milliseconds, **without blocking** the event loop. Calling it again inside `func` creates a repeating timer:

            ```python
            def tick():
                clock.config(text=time.strftime("%H:%M:%S"))
                root.after(1000, tick)
            tick()
            ```

            It's used for clocks, animations, polling and auto-closing windows. `after_cancel(id)` stops a scheduled call. Never use `time.sleep()` in a GUI; it freezes the window.

            💡 Interview tip: contrast `after` with `sleep`; that comparison is exactly what interviewers check.
            """,
        ),
        iv(
            "advanced",
            "How would you structure a larger Tkinter application?",
            """
            - Put the app in a **class** (often subclassing `tk.Tk` or `tk.Frame`), so widgets and state live on `self` instead of globals.
            - Separate **logic** from the **UI**: pure functions (validation, calculations) in their own module, so they can be unit-tested without a window.
            - Use **frames per screen** and switch between them with `tkraise()`.
            - Use `ttk` widgets and styles for a consistent look, and `tk.StringVar`/`IntVar` to bind values to widgets.

            This is a simple form of the MVC (model-view-controller) idea.

            💡 Interview tip: emphasise "logic in testable functions"; it's the same principle as this topic's coding questions.
            """,
        ),
        iv(
            "advanced",
            "What are Tkinter variable classes like StringVar?",
            """
            `tk.StringVar`, `IntVar`, `DoubleVar` and `BooleanVar` hold a value that widgets can **bind** to with `textvariable=` or `variable=`. When the variable changes, every bound widget updates automatically, and vice versa:

            ```python
            name = tk.StringVar(value="Asha")
            tk.Entry(root, textvariable=name).pack()
            tk.Label(root, textvariable=name).pack()   # mirrors the entry
            name.trace_add("write", lambda *a: print(name.get()))
            ```

            `trace_add` runs a callback whenever the value changes, which is useful for live validation.

            💡 Interview tip: mention `trace_add` for live validation; it shows you've built real forms.
            """,
        ),
    ],
    [
        prob(
            "tk-geometry-string",
            "Build a geometry string",
            "easy",
            """
            `root.geometry()` takes a string like `"400x300+100+50"` (width x height + x + y). Write `geometry_string(width, height, x, y)` that builds it. This is the value your code would pass to `root.geometry(...)`.

            **Example:** `geometry_string(400, 300, 100, 50)` returns `"400x300+100+50"`.
            """,
            "geometry_string",
            '''
            def geometry_string(width, height, x, y):
                """Return the Tkinter geometry string 'WxH+X+Y'."""
                return f"{width}x{height}"
            ''',
            [
                ("(400, 300, 100, 50)", "'400x300+100+50'"),
                ("(800, 600, 0, 0)", "'800x600+0+0'"),
                ("(1, 1, 0, 0)", "'1x1+0+0'"),
                ("(1920, 1080, 10, 20)", "'1920x1080+10+20'"),
                ("(360, 200, 999, 1)", "'360x200+999+1'"),
            ],
            [
                "An f-string can join all four numbers: `f\"{width}x{height}+...\"`.",
                "The order is width, height, x, y with `x`, `+`, `+` in between.",
            ],
            '''
            def geometry_string(width, height, x, y):
                """Return the Tkinter geometry string 'WxH+X+Y'."""
                return f"{width}x{height}+{x}+{y}"
            ''',
        ),
        prob(
            "tk-center-window",
            "Centre a window on the screen",
            "medium",
            """
            To open a window in the middle of the screen, you need its top-left position. Write `center_geometry(screen_w, screen_h, win_w, win_h)` that returns the geometry string `"WxH+X+Y"` with `X = (screen_w - win_w) // 2` and `Y = (screen_h - win_h) // 2`. If the window is bigger than the screen, use 0 for that coordinate.

            In a real app you'd call it as `root.geometry(center_geometry(root.winfo_screenwidth(), root.winfo_screenheight(), 400, 300))`.

            **Example:** `center_geometry(1920, 1080, 400, 300)` returns `"400x300+760+390"`.
            """,
            "center_geometry",
            '''
            def center_geometry(screen_w, screen_h, win_w, win_h):
                """Return 'WxH+X+Y' that centres the window on the screen."""
                return f"{win_w}x{win_h}+0+0"
            ''',
            [
                ("(1920, 1080, 400, 300)", "'400x300+760+390'"),
                ("(1366, 768, 360, 200)", "'360x200+503+284'"),
                ("(800, 600, 800, 600)", "'800x600+0+0'"),
                ("(800, 600, 1000, 300)", "'1000x300+0+150'"),
                ("(1280, 720, 1, 1)", "'1x1+639+359'"),
            ],
            [
                "Compute `x = (screen_w - win_w) // 2` and the same for `y`.",
                "Use `max(0, ...)` so an oversized window starts at 0.",
            ],
            '''
            def center_geometry(screen_w, screen_h, win_w, win_h):
                """Return 'WxH+X+Y' that centres the window on the screen."""
                x = max(0, (screen_w - win_w) // 2)    # never off-screen to the left
                y = max(0, (screen_h - win_h) // 2)
                return f"{win_w}x{win_h}+{x}+{y}"
            ''',
        ),
        prob(
            "tk-grid-positions",
            "Plan a grid layout",
            "hard",
            """
            A button panel places widgets with `grid()`, filling each row left to right before moving to the next. Write `grid_positions(names, columns)` that returns a list of `(name, row, column)` tuples for the given widget names. If `columns` is less than 1, return an empty list.

            This is the plan a calculator keypad loop would use: `tk.Button(...).grid(row=row, column=col)`.

            **Example:** `grid_positions(["7", "8", "9", "/"], 3)` returns `[("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 1, 0)]`.
            """,
            "grid_positions",
            '''
            def grid_positions(names, columns):
                """Return (name, row, column) for each widget, filling rows left to right."""
                return [(name, 0, 0) for name in names]
            ''',
            [
                ("(['7', '8', '9', '/'], 3)", "[('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 1, 0)]"),
                ("(['OK', 'Cancel'], 2)", "[('OK', 0, 0), ('Cancel', 0, 1)]"),
                ("([], 4)", "[]"),
                ("(['a', 'b', 'c'], 1)", "[('a', 0, 0), ('b', 1, 0), ('c', 2, 0)]"),
                ("(['x', 'y'], 0)", "[]"),
            ],
            [
                "With `enumerate`, the index `i` gives `row = i // columns` and `col = i % columns`.",
                "Guard against `columns < 1` first to avoid dividing by zero.",
            ],
            '''
            def grid_positions(names, columns):
                """Return (name, row, column) for each widget, filling rows left to right."""
                if columns < 1:
                    return []
                # divmod gives (row, column) for each position i
                return [(name, *divmod(i, columns)) for i, name in enumerate(names)]
            ''',
        ),
    ],
    [
        "Window disappears instantly? Ask me what your program is missing at the end.",
        "Widget not showing? I'll hint at the second step every widget needs.",
        "Button runs its function at start-up? Ask me about `command=func` vs `command=func()`.",
        "Not sure whether to use pack or grid? Describe your layout and I'll suggest one.",
    ],
)
