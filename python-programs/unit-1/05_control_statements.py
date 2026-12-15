"""
PyLearn - Unit I: Introduction to Python
Topic 5: Control statements
Sub-points: break, continue, pass, loop else
How to run: python 05_control_statements.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/1/control-statements).
"""

# Example 1: Find the first century with break
print("--- Example 1: Find the first century with break ---")
scores = [45, 78, 12, 104, 66, 131]

for position, runs in enumerate(scores, start=1):
    print(f"Checking innings {position}: {runs} runs")
    if runs >= 100:
        print(f"First century in innings {position}!")
        break

print("Search finished")

# Example 2: Skip odd numbers and absent students with continue
print("--- Example 2: Skip odd numbers and absent students with continue ---")
even_total = 0
for n in range(1, 11):
    if n % 2 == 1:
        continue           # odd: skip the rest
    even_total += n
print("Sum of even numbers 1-10:", even_total)

attendance = {"Asha": 92, "Ravi": None, "Meena": 85, "Kabir": None}
for name, marks in attendance.items():
    if marks is None:
        print(f"{name} was absent, skipping")
        continue
    print(f"{name} scored {marks}")

# Example 3: First prime after a number (break + loop else)
print("--- Example 3: First prime after a number (break + loop else) ---")
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            break              # found a divisor: not prime
    else:
        return True            # no break: no divisor found
    return False

start = 90
candidate = start + 1
while not is_prime(candidate):
    candidate += 1
print(f"First prime after {start} is {candidate}")
print([n for n in range(2, 30) if is_prime(n)])

# Example 4: pass as a placeholder
print("--- Example 4: pass as a placeholder ---")
def apply_discount(price):
    pass        # to be written later; returns None for now

print("Discount result:", apply_discount(500))

for month in ["Jan", "Feb", "Mar"]:
    if month == "Feb":
        pass    # no special rule for February yet
    print("Processing", month)

class Coupon:
    pass        # an empty class is still valid

print("Coupon object created:", type(Coupon()).__name__)
