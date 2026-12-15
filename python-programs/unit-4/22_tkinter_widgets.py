"""
PyLearn - Unit IV: GUI Programming
Topic 22: Tkinter widgets
Sub-points: Frame, Button, Label, Entry
How to run: python 22_tkinter_widgets.py   (opens a desktop window for each example; close it to see the next)
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/4/tkinter-widgets).
"""

# Example 1: Labels and buttons with colours
print("--- Example 1: Labels and buttons with colours ---")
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

# Example 2: Login form with Entry
print("--- Example 2: Login form with Entry ---")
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

# Example 3: Simple calculator
print("--- Example 3: Simple calculator ---")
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

# Example 4: Temperature converter
print("--- Example 4: Temperature converter ---")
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
