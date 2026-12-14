"""
PyLearn - Unit IV: GUI Programming
Topic 21: GUI introduction and Tkinter programming
Sub-points: event-driven programming, Tk(), title, geometry, mainloop, pack/grid/place
How to run: python 21_tkinter_intro.py   (opens a desktop window - cannot run in a browser)
"""
import tkinter as tk

def counter_app():
    """Example 1-4 combined: window, label, button event, three layout managers."""
    root = tk.Tk()                      # 1. create the main window
    root.title("PyLearn - Tkinter Intro")
    root.geometry("360x260")

    # 2. pack(): stack widgets top to bottom
    tk.Label(root, text="Hello, Tkinter!", font=("Arial", 16)).pack(pady=8)

    # 3. events: a button calls a function when clicked
    count = tk.IntVar(value=0)
    tk.Label(root, textvariable=count, font=("Arial", 24)).pack()
    tk.Button(root, text="Click me", command=lambda: count.set(count.get() + 1)).pack(pady=4)

    # 4. grid(): rows and columns inside a frame
    frame = tk.Frame(root)
    frame.pack(pady=8)
    for r in range(2):
        for c in range(3):
            tk.Label(frame, text=f"({r},{c})", relief="ridge", width=6).grid(row=r, column=c)

    # place(): exact x/y position
    tk.Label(root, text="placed", fg="gray").place(x=290, y=230)

    root.after(30000, root.destroy)     # auto-close after 30s so scripts don't hang
    root.mainloop()                     # 5. start the event loop

if __name__ == "__main__":
    counter_app()
