"""
PyLearn - Unit IV: GUI Programming
Topic 22: Tkinter widgets - Frame, Button, Label, Entry
Sub-points: Frame, Button(command), Label(text/font/fg/bg), Entry(get/insert/delete)
How to run: python 22_tkinter_widgets.py   (opens a desktop window - cannot run in a browser)
"""
import tkinter as tk

# Logic functions (pure Python - these are what the coding questions test)
def convert_c_to_f(c):
    return round(c * 9 / 5 + 32, 1)

def validate_login(user, pwd):
    return user == "student" and pwd == "demo123"

def main():
    root = tk.Tk()
    root.title("PyLearn - Widgets")
    root.geometry("380x300")

    # Frame 1: temperature converter (Label + Entry + Button)
    f1 = tk.Frame(root, bd=2, relief="groove", padx=8, pady=8)
    f1.pack(fill="x", padx=10, pady=6)
    tk.Label(f1, text="Celsius:").grid(row=0, column=0)
    c_entry = tk.Entry(f1, width=10)
    c_entry.grid(row=0, column=1)
    result = tk.Label(f1, text="= ? F", fg="blue")
    result.grid(row=0, column=3, padx=6)

    def on_convert():
        try:
            result.config(text=f"= {convert_c_to_f(float(c_entry.get()))} F")
        except ValueError:
            result.config(text="Enter a number")
    tk.Button(f1, text="Convert", command=on_convert).grid(row=0, column=2)

    # Frame 2: login form
    f2 = tk.Frame(root, bd=2, relief="groove", padx=8, pady=8)
    f2.pack(fill="x", padx=10, pady=6)
    tk.Label(f2, text="User").grid(row=0, column=0, sticky="w")
    user = tk.Entry(f2)
    user.grid(row=0, column=1)
    tk.Label(f2, text="Password").grid(row=1, column=0, sticky="w")
    pwd = tk.Entry(f2, show="*")
    pwd.grid(row=1, column=1)
    status = tk.Label(f2, text="", bg="white")
    status.grid(row=3, column=0, columnspan=2, pady=4)

    def on_login():
        ok = validate_login(user.get(), pwd.get())
        status.config(text="Welcome!" if ok else "Wrong details", fg="green" if ok else "red")
        pwd.delete(0, tk.END)
    tk.Button(f2, text="Login", command=on_login).grid(row=2, column=1, sticky="e")

    user.insert(0, "student")
    root.after(30000, root.destroy)
    root.mainloop()

if __name__ == "__main__":
    print("convert_c_to_f(100) =", convert_c_to_f(100))
    print("validate_login('student','demo123') =", validate_login("student", "demo123"))
    main()
