"""
PyLearn - Unit I: Introduction to Python
Topic 5: Control statements
Sub-points: break, continue, pass, loop-else
How to run: python 05_control_statements.py
"""

# Example 1: break - stop at the first negative balance
print("--- Example 1: break ---")
transactions = [500, -200, 300, -900, 100]
balance = 0
for t in transactions:
    balance += t
    if balance < 0:
        print("Overdrawn! Stopping.")
        break
    print("Balance:", balance)

# Example 2: continue - skip odd numbers
print("--- Example 2: continue ---")
for n in range(1, 11):
    if n % 2 != 0:
        continue
    print(n, end=" ")
print()

# Example 3: pass - placeholder
print("--- Example 3: pass ---")
def future_feature():
    pass  # to be written later
print("future_feature() returned", future_feature())

# Example 4: loop-else - is it prime?
print("--- Example 4: loop-else ---")
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            break
    else:
        return True
    return False

print([x for x in range(1, 30) if is_prime(x)])
