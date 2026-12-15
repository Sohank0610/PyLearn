"""
PyLearn - Unit V: Python Libraries
Topic 23: Statistical analysis
Sub-points: NumPy, SciPy, Pandas, StatsModels
How to run: python 23_statistical_analysis.py   (examples whose libraries are missing print SKIP; set PYLEARN_FAST=1 to skip the slow ones)
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/5/statistical-analysis).
Install the libraries with: pip install -r ../requirements-unit5.txt
"""
import importlib.util
import os

PIP_NAMES = {'numpy': 'numpy', 'pandas': 'pandas', 'scipy': 'scipy', 'statsmodels': 'statsmodels'}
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


# Example 1: NumPy: vectorised marks processing
print("--- Example 1: NumPy: vectorised marks processing ---")
if have('numpy'):
    import numpy as np

    marks = np.array([78, 92, 65, 40, 88, 33, 71])
    print("Marks:", marks)
    print("With 5 grace marks:", marks + 5)
    print("Passed (>= 35):", marks[marks >= 35])
    print("Number passed:", int((marks >= 35).sum()), "of", marks.size)

    print("Mean:", round(float(marks.mean()), 2))
    print("Median:", float(np.median(marks)))
    print("Std (population):", round(float(marks.std()), 2))
    print("Highest:", int(marks.max()), "| Lowest:", int(marks.min()))

    scaled = (marks - marks.min()) / (marks.max() - marks.min())
    print("Scaled 0-1:", np.round(scaled, 2))

# Example 2: Pandas: reading a CSV and describing it
print("--- Example 2: Pandas: reading a CSV and describing it ---")
if have('pandas'):
    import io
    import pandas as pd

    csv = "name,class,maths,science\nAsha,A,88,92\nRavi,B,72,65\nMeena,A,95,89\nKabir,B,58,70\nZoya,A,81,77\nArjun,B,66,81\n"
    df = pd.read_csv(io.StringIO(csv))

    print(df)
    print("Shape:", df.shape)
    print(df[["maths", "science"]].describe().round(2))
    print("Toppers in maths (> 80):")
    print(df[df["maths"] > 80][["name", "maths"]])

# Example 3: groupby and a t-test with SciPy
print("--- Example 3: groupby and a t-test with SciPy ---")
if have('pandas', 'scipy'):
    import io
    import pandas as pd
    from scipy import stats

    csv = "name,class,maths\nAsha,A,88\nRavi,B,72\nMeena,A,95\nKabir,B,58\nZoya,A,81\nArjun,B,66\nLata,A,90\nDev,B,70\n"
    df = pd.read_csv(io.StringIO(csv))

    summary = df.groupby("class")["maths"].agg(["mean", "min", "max", "count"])
    print(summary)

    a = df[df["class"] == "A"]["maths"]
    b = df[df["class"] == "B"]["maths"]
    t, p = stats.ttest_ind(a, b)
    print(f"t = {t:.3f}, p-value = {p:.4f}")
    print("Significant difference?", "Yes" if p < 0.05 else "No")

# Example 4: StatsModels: marks vs hours studied (OLS)
print("--- Example 4: StatsModels: marks vs hours studied (OLS) ---")
if have('numpy', 'statsmodels'):
    import numpy as np
    import statsmodels.api as sm

    hours = np.array([1, 2, 3, 4, 5, 6, 7, 8])
    marks = np.array([35, 42, 50, 55, 63, 70, 74, 85])

    X = sm.add_constant(hours)            # column of 1s for the intercept
    model = sm.OLS(marks, X).fit()

    intercept, slope = model.params
    print(f"marks = {intercept:.2f} + {slope:.2f} x hours")
    print("R-squared:", round(model.rsquared, 4))
    print("Predicted marks for 9 hours:", round(intercept + slope * 9, 1))
    print(model.summary().tables[1])      # coefficient table only
