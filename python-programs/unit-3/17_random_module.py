"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 17: The random module
Sub-points: randint and random, choice, choices, sample, shuffle, seed()
How to run: python 17_random_module.py
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/3/random-module).
"""

# Example 1: Random numbers with a fixed seed
print("--- Example 1: Random numbers with a fixed seed ---")
import random

random.seed(42)          # same seed -> same output on every run
print("random():", round(random.random(), 4))
print("Dice roll:", random.randint(1, 6))
print("Multiple of 5 below 100:", random.randrange(0, 100, 5))
print("Temperature:", round(random.uniform(20, 35), 1))

random.seed(42)          # reset -> the sequence starts again
print("random() again:", round(random.random(), 4))

# Example 2: choice, choices and sample
print("--- Example 2: choice, choices and sample ---")
import random
random.seed(42)

team = ["Asha", "Ravi", "Meena", "Kabir", "Zoya", "Arjun"]
print("Captain:", random.choice(team))
print("5 coin tosses:", random.choices(["Heads", "Tails"], k=5))
print("Raffle winners:", random.sample(team, 3))

loaded = random.choices([1, 2, 3, 4, 5, 6], weights=[1, 1, 1, 1, 1, 5], k=10)
print("Loaded die:", loaded)
print("Sixes:", loaded.count(6))

# Example 3: Dice game: who rolls higher?
print("--- Example 3: Dice game: who rolls higher? ---")
import random
random.seed(7)

scores = {"Asha": 0, "Ravi": 0}
for round_no in range(1, 6):
    a, r = random.randint(1, 6), random.randint(1, 6)
    if a > r:
        scores["Asha"] += 1
        result = "Asha"
    elif r > a:
        scores["Ravi"] += 1
        result = "Ravi"
    else:
        result = "Tie"
    print(f"Round {round_no}: Asha {a} vs Ravi {r} -> {result}")
print("Final score:", scores)

# Example 4: Shuffle quiz questions and make an OTP
print("--- Example 4: Shuffle quiz questions and make an OTP ---")
import random
random.seed(42)

questions = ["What is a list?", "Define a tuple.", "What does len() do?", "Explain range()."]
shuffled = random.sample(questions, len(questions))   # copy, original kept
random.shuffle(questions)                             # in place, returns None
print("Shuffled copy:", shuffled)
print("Shuffled in place:", questions)

otp = "".join(random.choice("0123456789") for _ in range(6))
print("Demo OTP:", otp, "| length:", len(otp))
print("shuffle returns:", random.shuffle([1, 2, 3]))
