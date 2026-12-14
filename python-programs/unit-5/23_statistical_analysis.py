"""
PyLearn - Unit V: Python Libraries
Topic 23: Statistical analysis - NumPy, SciPy, Pandas, StatsModels
How to run: python 23_statistical_analysis.py   (pip install -r ../requirements-unit5.txt)
"""
import io
import statistics
from _optional import try_import

marks = [78, 85, 92, 66, 70, 88, 95, 59]

# Example 0: standard library baseline (always runs)
print("--- Example 0: statistics (stdlib) ---")
print("mean:", statistics.mean(marks), "median:", statistics.median(marks))

np = try_import("numpy")
if np:
    print("--- Example 1: NumPy ---")
    a = np.array(marks)
    print("mean:", a.mean(), "std:", round(a.std(), 2))
    print("above 80:", a[a > 80])
    print("scaled:", np.round((a - a.min()) / (a.max() - a.min()), 2))

pd = try_import("pandas")
if pd:
    print("--- Example 2: Pandas ---")
    csv = io.StringIO("name,section,marks\nAsha,A,78\nRavi,B,85\nMeena,A,92\nJohn,B,66\nSara,A,70\n")
    df = pd.read_csv(csv)
    print(df.groupby("section")["marks"].mean())
    print(df.describe().loc[["mean", "max"]])

scipy = try_import("scipy")
if scipy:
    from scipy import stats
    print("--- Example 3: SciPy t-test ---")
    t, p = stats.ttest_ind([78, 92, 70], [85, 66, 59])
    print(f"t={t:.3f} p={p:.3f}")

sm = try_import("statsmodels.api", "statsmodels")
if sm and np:
    print("--- Example 4: StatsModels OLS ---")
    hours = np.array([1, 2, 3, 4, 5, 6])
    score = np.array([50, 55, 65, 70, 78, 85])
    model = sm.OLS(score, sm.add_constant(hours)).fit()
    print("intercept, slope:", np.round(model.params, 2))
    print("R-squared:", round(model.rsquared, 3))
