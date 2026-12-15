"""
PyLearn - Unit II: Classes, Objects & Inheritance
Topic 11: Classes as user-defined data types
Sub-points: class syntax, Attributes and methods, __init__, Class vs instance attributes
How to run: python 11_classes_user_defined_types.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/2/classes-user-defined-types).
"""

# Example 1: Your first class: BankAccount
print("--- Example 1: Your first class: BankAccount ---")
class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited Rs {amount}. Balance: Rs {self.balance}")

acc = BankAccount("Asha", 5000)
print("Holder:", acc.holder, "| Balance:", acc.balance)
acc.deposit(1500)
acc.deposit(250)
print("Final balance:", acc.balance)

# Example 2: Methods that check rules
print("--- Example 2: Methods that check rules ---")
class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            return "Amount must be positive"
        if amount > self.balance:
            return f"Declined: only Rs {self.balance} available"
        self.balance -= amount
        return f"Withdrew Rs {amount}. Balance: Rs {self.balance}"

acc = BankAccount("Ravi", 2000)
print(acc.withdraw(500))
print(acc.withdraw(5000))
print(acc.withdraw(-50))
print("Balance is still Rs", acc.balance)

# Example 3: Class attributes vs instance attributes
print("--- Example 3: Class attributes vs instance attributes ---")
class BankAccount:
    bank_name = "PyLearn Bank"      # shared by every account
    interest_rate = 4.0

    def __init__(self, holder, balance):
        self.holder = holder         # different for each account
        self.balance = balance

    def yearly_interest(self):
        return self.balance * BankAccount.interest_rate / 100

a = BankAccount("Asha", 10000)
b = BankAccount("Ravi", 5000)
print(a.bank_name, "|", b.bank_name)
print("Interest:", a.yearly_interest(), b.yearly_interest())

BankAccount.interest_rate = 5.0       # change for everyone
print("New interest:", a.yearly_interest(), b.yearly_interest())
print(a.holder, "has", a.balance, "|", b.holder, "has", b.balance)

# Example 4: A class is a new data type
print("--- Example 4: A class is a new data type ---")
class Ticket:
    def __init__(self, passenger, origin, dest, fare):
        self.passenger = passenger
        self.origin = origin
        self.dest = dest
        self.fare = fare

    def summary(self):
        return f"{self.passenger}: {self.origin} -> {self.dest} (Rs {self.fare})"

tickets = [
    Ticket("Asha", "Pune", "Mumbai", 350),
    Ticket("Ravi", "Delhi", "Agra", 520),
    Ticket("Zoya", "Chennai", "Madurai", 640),
]
for t in tickets:
    print(t.summary())
print("Type:", type(tickets[0]).__name__, "| isinstance?", isinstance(tickets[0], Ticket))
print("Total fares: Rs", sum(t.fare for t in tickets))
