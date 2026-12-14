"""
PyLearn - Unit V: Python Libraries
Topic 24: Data visualization - Matplotlib, Seaborn, Plotly
How to run: python 24_data_visualization.py   (saves PNG/HTML files next to this script)
"""
from pathlib import Path
from _optional import try_import

OUT = Path(__file__).parent / "plots"
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [120, 150, 90, 200, 170]

mpl = try_import("matplotlib")
if mpl:
    mpl.use("Agg")                     # no window needed
    import matplotlib.pyplot as plt
    OUT.mkdir(exist_ok=True)
    print("--- Example 1: Matplotlib line + bar ---")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3))
    ax1.plot(months, sales, marker="o"); ax1.set_title("Sales (line)")
    ax2.bar(months, sales, color="orange"); ax2.set_title("Sales (bar)")
    fig.tight_layout(); fig.savefig(OUT / "24_matplotlib.png"); plt.close(fig)
    print("saved plots/24_matplotlib.png")

sns = try_import("seaborn")
if sns and mpl:
    print("--- Example 2: Seaborn histogram ---")
    data = [55, 60, 62, 70, 71, 75, 78, 80, 85, 90, 92, 95]
    ax = sns.histplot(data, bins=5)
    ax.set_title("Marks distribution")
    ax.figure.savefig(OUT / "24_seaborn.png"); plt.close(ax.figure)
    print("saved plots/24_seaborn.png")

px = try_import("plotly.express", "plotly")
if px:
    print("--- Example 3: Plotly interactive bar ---")
    OUT.mkdir(exist_ok=True)
    fig = px.bar(x=months, y=sales, title="Sales (interactive)")
    fig.write_html(OUT / "24_plotly.html")
    print("saved plots/24_plotly.html (open in a browser)")

print("--- Example 4: Choosing a chart ---")
for goal, chart in [("trend over time", "line"), ("compare categories", "bar"),
                    ("distribution", "histogram"), ("relationship", "scatter")]:
    print(f"{goal:20} -> {chart}")
