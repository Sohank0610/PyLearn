"""
PyLearn - Unit III: Modules, Packages & Exceptions
Topic 17: The random module
Sub-points: random, randint, choice, choices, shuffle, sample, uniform, seed
How to run: python 17_random_module.py
"""
import random

random.seed(42)   # fixed seed -> same output every run (needed for checking answers)

# Example 1: Basic functions
print("--- Example 1: Basics ---")
print(random.randint(1, 6))
print(round(random.random(), 4))
print(round(random.uniform(10, 20), 2))

# Example 2: choice / choices / sample
print("--- Example 2: Choose ---")
team = ["Rohit", "Virat", "Gill", "Pant", "Jadeja"]
print(random.choice(team))
print(random.sample(team, 2))
print(random.choices(["H", "T"], k=5))

# Example 3: shuffle
print("--- Example 3: Shuffle ---")
cards = list(range(1, 8))
random.shuffle(cards)
print(cards)

# Example 4: Dice game and OTP
print("--- Example 4: Dice + OTP ---")
rolls = [random.randint(1, 6) for _ in range(5)]
print("Rolls:", rolls, "Total:", sum(rolls))
otp = "".join(random.choice("0123456789") for _ in range(6))
print("OTP:", otp)
