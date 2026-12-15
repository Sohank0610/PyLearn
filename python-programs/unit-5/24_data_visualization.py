"""
PyLearn - Unit V: Python Libraries
Topic 24: Data visualization
Sub-points: Matplotlib, Seaborn, Plotly
How to run: python 24_data_visualization.py   (examples whose libraries are missing print SKIP; set PYLEARN_FAST=1 to skip the slow ones)
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/5/data-visualization).
Install the libraries with: pip install -r ../requirements-unit5.txt
"""
import importlib.util
import os

PIP_NAMES = {'matplotlib': 'matplotlib', 'numpy': 'numpy', 'pandas': 'pandas', 'plotly': 'plotly', 'seaborn': 'seaborn'}
SLOW = set([])


def have(*modules):
    """True if every module is installed; otherwise print how to get it and skip the example."""
    if os.environ.get("PYLEARN_FAST") == "1" and SLOW.intersection(modules):
        print("SKIP: slow example (PYLEARN_FAST=1 is set)")
        return False
    missing = [m for m in modules if importlib.util.find_spec(m) is None]
    if missing:
        print("SKIP: install with pip install " + " ".join(sorted({PIP_NAMES[m] for m in missing})))
        return False
    return True


# Example 1: Line and bar charts with subplots
print("--- Example 1: Line and bar charts with subplots ---")
if have('matplotlib'):
    import matplotlib.pyplot as plt

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    sales = [120, 150, 90, 200, 170, 230]          # Rs thousand

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.5))
    ax1.plot(months, sales, marker="o", color="teal", label="2026")
    ax1.set_title("Monthly sales trend")
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Sales (Rs thousand)")
    ax1.legend()
    ax1.grid(alpha=0.3)

    ax2.bar(months, sales, color="orange")
    ax2.set_title("Sales by month")
    fig.tight_layout()
    plt.show()

    best = months[sales.index(max(sales))]
    print(f"Best month: {best} with Rs {max(sales)} thousand")

# Example 2: Scatter plot and histogram
print("--- Example 2: Scatter plot and histogram ---")
if have('matplotlib', 'numpy'):
    import matplotlib.pyplot as plt
    import numpy as np

    hours = np.array([1, 2, 2, 3, 4, 5, 5, 6, 7, 8])
    marks = np.array([35, 40, 48, 52, 58, 61, 66, 70, 78, 85])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.5))
    ax1.scatter(hours, marks, color="purple")
    ax1.set_title("Hours studied vs marks")
    ax1.set_xlabel("Hours")
    ax1.set_ylabel("Marks")

    ax2.hist(marks, bins=5, color="skyblue", edgecolor="black")
    ax2.set_title("Distribution of marks")
    ax2.set_xlabel("Marks")
    fig.tight_layout()
    plt.show()

    r = np.corrcoef(hours, marks)[0, 1]
    print(f"Correlation between hours and marks: {r:.3f}")

# Example 3: Seaborn: histogram, box plot and heatmap
print("--- Example 3: Seaborn: histogram, box plot and heatmap ---")
if have('matplotlib', 'pandas', 'seaborn'):
    import matplotlib.pyplot as plt
    import pandas as pd
    import seaborn as sns

    df = pd.DataFrame({
        "class": ["A"] * 6 + ["B"] * 6,
        "maths": [88, 95, 81, 90, 76, 84, 72, 58, 66, 70, 61, 75],
        "science": [92, 89, 77, 85, 80, 88, 65, 70, 81, 68, 60, 72],
        "english": [70, 82, 75, 68, 90, 74, 80, 77, 69, 85, 72, 66],
    })
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.6))
    sns.histplot(data=df, x="maths", hue="class", bins=6, ax=axes[0])
    sns.boxplot(data=df, x="class", y="maths", ax=axes[1])
    sns.heatmap(df[["maths", "science", "english"]].corr(), annot=True, fmt=".2f", cmap="Blues", ax=axes[2])
    axes[0].set_title("Maths marks by class")
    axes[1].set_title("Maths spread by class")
    axes[2].set_title("Subject correlations")
    fig.tight_layout()
    plt.show()
    print(df.groupby("class")["maths"].median())

# Example 4: Plotly Express: an interactive bar chart
print("--- Example 4: Plotly Express: an interactive bar chart ---")
if have('pandas', 'plotly'):
    import pandas as pd
    import plotly.express as px

    df = pd.DataFrame({
        "city": ["Mumbai", "Delhi", "Bengaluru", "Pune"] * 2,
        "year": ["2025"] * 4 + ["2026"] * 4,
        "sales": [420, 380, 300, 210, 480, 400, 360, 260],
    })
    fig = px.bar(df, x="city", y="sales", color="year", barmode="group",
                 title="Online sales by city (Rs lakh)", text="sales")
    fig.show()                             # interactive in Colab or a browser

    growth = df.pivot(index="city", columns="year", values="sales")
    growth["growth %"] = ((growth["2026"] / growth["2025"] - 1) * 100).round(1)
    print(growth.sort_values("growth %", ascending=False))
