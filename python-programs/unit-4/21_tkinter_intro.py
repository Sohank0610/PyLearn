"""
PyLearn - Unit IV: GUI Programming
Topic 21: GUI introduction and Tkinter programming
Sub-points: Event-driven programming, Tk() and mainloop(), pack, grid, place
How to run: python 21_tkinter_intro.py   (opens a desktop window for each example; close it to see the next)
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/4/tkinter-intro).
"""

# Example 1: Your first window
print("--- Example 1: Your first window ---")
import tkinter as tk

root = tk.Tk()                      # the main window
root.title("PyLearn - First Window")
root.geometry("360x200")            # width x height

welcome = tk.Label(root, text="Namaste, Tkinter!", font=("Arial", 18))
welcome.pack(pady=30)               # create, then place

tk.Label(root, text="Close this window to end the program.").pack()

root.mainloop()                     # wait for events until closed

# Example 2: Events: a click counter
print("--- Example 2: Events: a click counter ---")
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

# Example 3: pack: stacking widgets
print("--- Example 3: pack: stacking widgets ---")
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

# Example 4: grid: a registration form layout
print("--- Example 4: grid: a registration form layout ---")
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
