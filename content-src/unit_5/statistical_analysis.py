"""Unit V, topic 23: Statistical analysis (NumPy, SciPy, Pandas, StatsModels)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    5,
    theory(
        """
        Data analysis starts with four libraries: **NumPy** for fast arrays and maths, **Pandas** for tables (like Excel inside Python), **SciPy** for statistical tests, and **StatsModels** for regression models with detailed reports. All four run right here in your browser, so every example on this page is live. You'll analyse student marks, compare two classes and fit a simple model.
        """,
        [
            sec(
                "NumPy arrays and vectorisation",
                """
                A NumPy **array** (`np.array([78, 92, 65])`) stores numbers of one type in a compact block of memory. Its superpower is **vectorisation**: an operation applies to every element at once, with no Python loop:

                - `marks + 5` adds 5 grace marks to everyone
                - `marks * 1.1` scales all marks
                - `marks >= 35` gives an array of `True`/`False`, and `marks[marks >= 35]` keeps only passing marks (boolean indexing)

                Vectorised code is shorter **and** 10-100x faster than loops, because the work happens in optimised C code. Arrays have a `shape` (`(3,)` for 3 values, `(2, 3)` for 2 rows x 3 columns) and a `dtype` (`int64`, `float64`). **Broadcasting** lets arrays of different shapes combine, such as subtracting a row of averages from every row of a table.
                """,
                """
                import numpy as np
                marks = np.array([78, 92, 65, 40, 88])
                marks + 5                 # array([83, 97, 70, 45, 93])
                marks[marks >= 70]        # array([78, 92, 88])
                marks.shape, marks.dtype  # ((5,), dtype('int64'))
                """,
            ),
            sec(
                "Descriptive statistics: mean, median, standard deviation",
                """
                Three numbers summarise most datasets:

                - **Mean** (`np.mean`): the average. Sensitive to outliers; one topper with 100 pulls it up.
                - **Median** (`np.median`): the middle value when sorted. Robust to outliers, which is why salaries and house prices are usually reported as medians.
                - **Standard deviation** (`np.std`): how spread out values are around the mean. A small std means marks are bunched together; a large one means they vary a lot.

                Note: `np.std` uses the **population** formula by default (`ddof=0`), while Pandas' `.std()` uses the **sample** formula (`ddof=1`), so the two can give slightly different answers for the same data. Also useful: `np.min`, `np.max`, `np.percentile(marks, 90)` and `np.corrcoef(x, y)` for correlation.
                """,
                """
                np.mean(marks)            # 72.6
                np.median(marks)          # 78.0
                round(np.std(marks), 2)   # population std
                np.percentile(marks, 75)  # 88.0
                """,
            ),
            sec(
                "Pandas: Series, DataFrame, read_csv, groupby, describe",
                """
                **Pandas** organises data in labelled structures:

                - a **Series** is one labelled column: `pd.Series([78, 92], index=["Asha", "Ravi"])`
                - a **DataFrame** is a table of columns, like a spreadsheet

                `pd.read_csv("marks.csv")` loads a CSV file. Here we pass an `io.StringIO` text buffer instead of a file, which works exactly the same and runs in the browser.

                Everyday operations:

                - `df.head()`, `df.shape` and `df.describe()` for a quick overview (count, mean, std, min, quartiles, max)
                - `df["maths"]` to select a column and `df[df["maths"] > 80]` to filter rows
                - `df.loc[row_label, col]` to select by label and `df.iloc[0, 1]` by position
                - `df.groupby("class")["maths"].mean()` to compare groups, like a pivot table
                """,
                """
                import io
                import pandas as pd
                csv = "name,class,maths\\nAsha,A,88\\nRavi,B,72\\nMeena,A,95\\n"
                df = pd.read_csv(io.StringIO(csv))
                df.groupby("class")["maths"].mean()
                """,
            ),
            sec(
                "SciPy and StatsModels: tests and models",
                """
                **SciPy's `stats` module** answers questions like "Is Class A really better than Class B, or is the difference just luck?". The **independent t-test** `stats.ttest_ind(a, b)` compares two group means and returns a **p-value**: the probability of seeing a difference this large if the groups were actually the same. A common rule: if **p < 0.05**, call the difference **statistically significant**.

                **StatsModels** fits statistical models with full reports. **OLS** (ordinary least squares) linear regression finds the best straight line `y = intercept + slope × x`, for example marks versus hours studied. `model.params` gives the intercept and slope, `model.rsquared` says how much of the variation the line explains (0 to 1), and `model.summary()` prints a detailed report with p-values for each coefficient.

                Remember: correlation and regression show **association**, not proof of cause.
                """,
                """
                from scipy import stats
                t, p = stats.ttest_ind(class_a, class_b)

                import statsmodels.api as sm
                X = sm.add_constant(hours)        # adds the intercept column
                model = sm.OLS(marks, X).fit()
                model.params, model.rsquared
                """,
            ),
        ],
        [
            "NumPy arrays support vectorised maths: `marks + 5` updates every element without a loop.",
            "Boolean indexing (`a[a > 50]`) filters arrays; broadcasting combines different shapes.",
            "Mean is sensitive to outliers; the median is robust; std measures spread.",
            "`np.std` uses ddof=0 (population); Pandas `.std()` uses ddof=1 (sample).",
            "A DataFrame is a labelled table; `describe()` summarises every numeric column.",
            "`groupby(...).mean()` compares groups; `loc` selects by label, `iloc` by position.",
            "A t-test's p-value below 0.05 is commonly called statistically significant.",
            "OLS regression gives an intercept, a slope and R² (how much variation is explained).",
        ],
        [
            "Writing Python loops over NumPy arrays instead of using vectorised operations.",
            "Comparing `np.std` and Pandas `.std()` results without knowing they use different ddof.",
            "Forgetting `sm.add_constant(X)`, which forces the regression line through the origin.",
            "Treating p < 0.05 as proof that one thing causes another.",
            "Confusing `loc` (labels) with `iloc` (integer positions).",
        ],
    ),
    [
        ex(
            "NumPy: vectorised marks processing",
            '''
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
            ''',
            """
            Every operation works on the whole array at once: `marks + 5` adds grace marks to everyone and `marks >= 35` builds a True/False mask used to filter the passing marks. `.sum()` on the mask counts the Trues. The last lines min-max scale the marks to the range 0-1, a common step before machine learning.
            """,
        ),
        ex(
            "Pandas: reading a CSV and describing it",
            '''
            import io
            import pandas as pd

            csv = "name,class,maths,science\\nAsha,A,88,92\\nRavi,B,72,65\\nMeena,A,95,89\\nKabir,B,58,70\\nZoya,A,81,77\\nArjun,B,66,81\\n"
            df = pd.read_csv(io.StringIO(csv))

            print(df)
            print("Shape:", df.shape)
            print(df[["maths", "science"]].describe().round(2))
            print("Toppers in maths (> 80):")
            print(df[df["maths"] > 80][["name", "maths"]])
            ''',
            """
            `io.StringIO` turns the CSV text into a file-like object, so `pd.read_csv` reads it exactly as it would read a real file. `describe()` gives count, mean, std (sample formula), min, quartiles and max for each numeric column. Filtering with `df[df["maths"] > 80]` keeps only the rows where the condition is True.
            """,
        ),
        ex(
            "groupby and a t-test with SciPy",
            '''
            import io
            import pandas as pd
            from scipy import stats

            csv = "name,class,maths\\nAsha,A,88\\nRavi,B,72\\nMeena,A,95\\nKabir,B,58\\nZoya,A,81\\nArjun,B,66\\nLata,A,90\\nDev,B,70\\n"
            df = pd.read_csv(io.StringIO(csv))

            summary = df.groupby("class")["maths"].agg(["mean", "min", "max", "count"])
            print(summary)

            a = df[df["class"] == "A"]["maths"]
            b = df[df["class"] == "B"]["maths"]
            t, p = stats.ttest_ind(a, b)
            print(f"t = {t:.3f}, p-value = {p:.4f}")
            print("Significant difference?", "Yes" if p < 0.05 else "No")
            ''',
            """
            `groupby("class")` splits the table by class, and `agg` computes several statistics per group at once. `stats.ttest_ind` then tests whether the two classes' mean maths marks differ by more than chance would explain. The p-value is well below 0.05, so we call the difference significant (with only 4 students per class, a real study would want more data).
            """,
        ),
        ex(
            "StatsModels: marks vs hours studied (OLS)",
            '''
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
            ''',
            """
            `sm.add_constant` adds the intercept term, and `sm.OLS(...).fit()` finds the best-fitting line. Each extra hour of study is associated with about 6.9 more marks, and R² close to 1 means the line explains almost all the variation in this small dataset. We print only the coefficient table from `summary()`; the full report also includes a date and time, which change every run.
            """,
        ),
    ],
    [
        mcq(
            "What does `np.array([10, 20, 30]) * 2` produce?",
            ["array([20, 40, 60])", "[10, 20, 30, 10, 20, 30]", "array([10, 20, 30, 2])", "An error"],
            "array([20, 40, 60])",
            "NumPy applies the operation to every element (vectorisation). Multiplying a plain Python list by 2 would repeat it instead.",
        ),
        mcq(
            "Which statistic is least affected by one extremely high value?",
            ["Median", "Mean", "Standard deviation", "Maximum"],
            "Median",
            "The median depends only on the middle position, so a single outlier barely moves it, unlike the mean and std.",
        ),
        mcq(
            "What is the difference between `df.loc` and `df.iloc`?",
            [
                "loc selects by labels; iloc selects by integer positions",
                "loc is faster; iloc is slower",
                "loc selects columns; iloc selects rows",
                "There is no difference",
            ],
            "loc selects by labels; iloc selects by integer positions",
            "`df.loc[\"Asha\", \"maths\"]` uses index and column labels, while `df.iloc[0, 1]` uses 0-based positions.",
        ),
        mcq(
            "A t-test between two classes gives p = 0.003. What is the usual conclusion?",
            [
                "The difference in means is statistically significant",
                "The classes are identical",
                "Class A caused the higher marks",
                "The test failed",
            ],
            "The difference in means is statistically significant",
            "p < 0.05 means a difference this large would be unlikely if the groups were the same. It doesn't prove what caused it.",
        ),
        out(
            "What is printed?",
            '''
            import numpy as np
            a = np.array([4, 8, 15, 16, 23, 42])
            print(a[a % 2 == 0], int(a.sum()))
            ''',
            "The mask `a % 2 == 0` keeps the even numbers (4, 8, 16, 42), and the sum of all six numbers is 108.",
        ),
        out(
            "What is the output?",
            '''
            import pandas as pd
            s = pd.Series([70, 85, 90], index=["Asha", "Ravi", "Zoya"])
            print(s["Ravi"], s.idxmax(), round(s.mean(), 1))
            ''',
            "Label indexing gives Ravi's 85, `idxmax()` returns the label of the largest value (Zoya) and the mean is 81.7.",
        ),
        out(
            "What does this print?",
            '''
            import numpy as np
            m = np.array([[1, 2, 3], [4, 5, 6]])
            print(m.shape, m.sum(axis=0), m.mean(axis=1))
            ''',
            "The array has 2 rows and 3 columns. `axis=0` adds down the columns (5, 7, 9) and `axis=1` averages across each row (2.0 and 5.0).",
        ),
        fill(
            "Fill in the function that gives the middle value of the sorted marks.",
            '''
            import numpy as np
            marks = np.array([50, 90, 70, 60, 80])
            print(np.____(marks))
            ''',
            "median",
            "`np.median` sorts the values internally and returns the middle one, here 70.",
        ),
        fill(
            "Fill in the method that gives count, mean, std and quartiles for every numeric column.",
            '''
            import pandas as pd
            df = pd.DataFrame({"maths": [60, 70, 80], "science": [65, 75, 85]})
            print(df.____())
            ''',
            "describe",
            "`describe()` returns a summary table: count, mean, std, min, 25%, 50%, 75% and max.",
        ),
        fill(
            "Fill in the method that groups the rows before taking the mean.",
            '''
            import pandas as pd
            df = pd.DataFrame({"city": ["Pune", "Delhi", "Pune"], "sales": [100, 80, 140]})
            print(df.____("city")["sales"].mean())
            ''',
            "groupby",
            "`groupby(\"city\")` splits the rows by city, so `.mean()` gives each city's average sales.",
        ),
    ],
    [
        iv(
            "basic",
            "Why is NumPy faster than Python lists for numerical work?",
            """
            - **Contiguous memory**: a NumPy array stores raw numbers of one type side by side, while a list stores pointers to separate Python objects.
            - **Vectorisation**: operations run as optimised C loops over the whole array instead of a slow Python-level loop.
            - **No type checks per element**: the dtype is fixed, so there's no per-item type checking.
            - It uses SIMD instructions and BLAS libraries for linear algebra.

            Typical speed-ups are 10-100x.

            💡 Interview tip: say "contiguous memory plus vectorised C loops"; those two phrases cover the answer.
            """,
        ),
        iv(
            "basic",
            "What is the difference between a Series and a DataFrame?",
            """
            - A **Series** is a one-dimensional labelled array: a single column with an index.
            - A **DataFrame** is a two-dimensional labelled table: several Series (columns) that share the same index.

            ```python
            s = pd.Series([88, 72], index=["Asha", "Ravi"])
            df = pd.DataFrame({"maths": [88, 72], "science": [92, 65]})
            df["maths"]   # selecting one column returns a Series
            ```

            💡 Interview tip: mention that each DataFrame column is a Series; it shows you understand the structure.
            """,
        ),
        iv(
            "basic",
            "What is the difference between `loc` and `iloc`?",
            """
            - **`loc`** selects by **labels**: `df.loc["Asha", "maths"]`, `df.loc[df["maths"] > 80]`. Label slices **include** the end (`df.loc["a":"c"]`).
            - **`iloc`** selects by **integer position**: `df.iloc[0, 1]`, `df.iloc[:3]`. Position slices **exclude** the end, like Python.

            Use `loc` for readable, label-based code and boolean filters, and `iloc` when you need "the first 5 rows" regardless of labels.

            💡 Interview tip: the inclusive-vs-exclusive slice difference is the detail interviewers check.
            """,
        ),
        iv(
            "basic",
            "What do mean, median and standard deviation tell you?",
            """
            - **Mean**: the average value; affected strongly by outliers.
            - **Median**: the middle value; robust to outliers, so it's better for skewed data such as incomes.
            - **Standard deviation**: the typical distance of values from the mean, i.e. how spread out the data is.

            If the mean is much larger than the median, the data is **right-skewed** (a few very high values).

            💡 Interview tip: the mean-vs-median skew observation shows you can interpret numbers, not just compute them.
            """,
        ),
        iv(
            "intermediate",
            "What is broadcasting in NumPy?",
            """
            **Broadcasting** lets NumPy combine arrays of different shapes without copying data. Dimensions are compared from the right: they're compatible if they're equal or one of them is 1, and size-1 dimensions are stretched to match.

            ```python
            marks = np.array([[80, 70], [60, 90]])   # shape (2, 2)
            avg = marks.mean(axis=0)                 # shape (2,)
            marks - avg                               # subtracts each column's mean
            ```

            Incompatible shapes raise `ValueError: operands could not be broadcast together`.

            💡 Interview tip: explain the "compare from the right" rule; it lets you predict any broadcast.
            """,
        ),
        iv(
            "intermediate",
            "How do you handle missing values in Pandas?",
            """
            - **Detect**: `df.isna().sum()` counts missing values per column.
            - **Drop**: `df.dropna()` removes rows with any NaN (`subset=` limits which columns count).
            - **Fill**: `df.fillna(0)`, `df["marks"].fillna(df["marks"].median())`, or `ffill()` for time series.
            - **Interpolate**: `df.interpolate()` for numeric sequences.

            The right choice depends on why the data is missing; dropping too many rows can bias the results.

            💡 Interview tip: saying "it depends on why the data is missing" shows analytical maturity.
            """,
        ),
        iv(
            "intermediate",
            "What does a p-value mean?",
            """
            A **p-value** is the probability of getting results at least as extreme as yours **if the null hypothesis were true** (for a t-test: if the two group means were really equal). A small p-value (commonly < 0.05) means the observed difference would be unusual under that assumption, so you reject the null hypothesis.

            It does **not** give the probability that the hypothesis is true, the size of the effect, or proof of causation. Always report the effect size alongside it.

            💡 Interview tip: stating what a p-value is *not* is what makes this answer strong.
            """,
        ),
        iv(
            "intermediate",
            "What does `groupby` do, and what is split-apply-combine?",
            """
            `groupby` implements **split-apply-combine**:

            1. **Split** the rows into groups by one or more keys.
            2. **Apply** a function to each group (mean, sum, count, or a custom function).
            3. **Combine** the results into a new Series or DataFrame.

            ```python
            df.groupby("class")["maths"].agg(["mean", "max"])
            df.groupby(["city", "year"])["sales"].sum()
            ```

            It's the Pandas equivalent of SQL's `GROUP BY` or an Excel pivot table.

            💡 Interview tip: connecting `groupby` to SQL `GROUP BY` helps interviewers from both backgrounds.
            """,
        ),
        iv(
            "advanced",
            "How do you interpret an OLS regression summary?",
            """
            Key parts of `model.summary()`:

            - **coef**: the intercept and slopes; each slope is the change in y per unit change in x.
            - **P>|t|**: the p-value for each coefficient; small values suggest the variable matters.
            - **[0.025 0.975]**: the 95% confidence interval for each coefficient.
            - **R-squared**: the share of variance explained; **adjusted R²** penalises adding useless variables.
            - **F-statistic**: tests whether the model as a whole is better than no predictors.

            Also check the residuals for patterns, because OLS assumes linearity and constant variance.

            💡 Interview tip: mentioning adjusted R² and residual checks shows you go beyond reading the headline number.
            """,
        ),
        iv(
            "advanced",
            "Why might `np.std` and Pandas `.std()` give different answers?",
            """
            They use different **degrees of freedom** by default:

            - `np.std(x)` uses `ddof=0`: divides by **n** (population standard deviation).
            - `pd.Series.std()` uses `ddof=1`: divides by **n - 1** (sample standard deviation, Bessel's correction).

            Sample std is slightly larger and is the right choice when your data is a sample estimating a bigger population. Make them agree with `np.std(x, ddof=1)` or `s.std(ddof=0)`.

            💡 Interview tip: naming "Bessel's correction" earns extra credit.
            """,
        ),
    ],
    [
        prob(
            "stats-normalize",
            "Min-max normalisation",
            "easy",
            """
            Write `normalize(scores)` that scales a list of numbers to the range 0-1 with `(x - min) / (max - min)`, rounding each result to 2 decimals. If all scores are equal (or the list is empty), return a list of `0.0`s of the same length.

            **Example:** `normalize([50, 75, 100])` returns `[0.0, 0.5, 1.0]`.
            """,
            "normalize",
            '''
            def normalize(scores):
                """Scale scores to 0-1 (rounded to 2 places)."""
                return scores
            ''',
            [
                ("([50, 75, 100],)", "[0.0, 0.5, 1.0]"),
                ("([10, 20, 30, 40],)", "[0.0, 0.33, 0.67, 1.0]"),
                ("([],)", "[]"),
                ("([7, 7, 7],)", "[0.0, 0.0, 0.0]"),
                ("([-5, 0, 5],)", "[0.0, 0.5, 1.0]"),
            ],
            [
                "Compute `low = min(scores)` and `high = max(scores)` once (handle the empty list first).",
                "If `high == low`, every scaled value would divide by zero, so return zeros.",
            ],
            '''
            def normalize(scores):
                """Scale scores to 0-1 (rounded to 2 places)."""
                if not scores:
                    return []
                low, high = min(scores), max(scores)
                if high == low:                          # avoid dividing by zero
                    return [0.0] * len(scores)
                return [round((x - low) / (high - low), 2) for x in scores]
            ''',
        ),
        prob(
            "stats-moving-average",
            "Moving average",
            "medium",
            """
            Write `moving_average(values, k)` that returns the average of every window of `k` consecutive values, rounded to 2 places. There are `len(values) - k + 1` windows. If `k` is less than 1 or larger than the list, return `[]`.

            Moving averages smooth noisy data such as daily sales or stock prices.

            **Example:** `moving_average([10, 20, 30, 40, 50], 3)` returns `[20.0, 30.0, 40.0]`.
            """,
            "moving_average",
            '''
            def moving_average(values, k):
                """Return the averages of each window of k consecutive values."""
                return []
            ''',
            [
                ("([10, 20, 30, 40, 50], 3)", "[20.0, 30.0, 40.0]"),
                ("([1, 2, 3, 4], 2)", "[1.5, 2.5, 3.5]"),
                ("([5, 6], 3)", "[]"),
                ("([4, 8, 6], 1)", "[4.0, 8.0, 6.0]"),
                ("([100, 120, 90, 110, 130, 95], 4)", "[105.0, 112.5, 106.25]"),
            ],
            [
                "Loop `for i in range(len(values) - k + 1)` and average `values[i:i + k]`.",
                "Return `[]` early when `k < 1 or k > len(values)`.",
            ],
            '''
            def moving_average(values, k):
                """Return the averages of each window of k consecutive values."""
                if k < 1 or k > len(values):
                    return []
                return [round(sum(values[i:i + k]) / k, 2) for i in range(len(values) - k + 1)]
            ''',
        ),
        prob(
            "stats-summary",
            "Five-number summary",
            "hard",
            """
            Write `summary(values)` that returns a dictionary with `count`, `mean`, `median` and `std` (population standard deviation, ddof=0), each float rounded to 2 places, using plain Python (no NumPy). For an empty list return `{"count": 0, "mean": None, "median": None, "std": None}`.

            The median of an even-length list is the average of the two middle values.

            **Example:** `summary([2, 4, 4, 4, 5, 5, 7, 9])` returns `{"count": 8, "mean": 5.0, "median": 4.5, "std": 2.0}`.
            """,
            "summary",
            '''
            def summary(values):
                """Return count, mean, median and population std (rounded to 2 places)."""
                return {"count": len(values), "mean": None, "median": None, "std": None}
            ''',
            [
                ("([2, 4, 4, 4, 5, 5, 7, 9],)", "{'count': 8, 'mean': 5.0, 'median': 4.5, 'std': 2.0}"),
                ("([10],)", "{'count': 1, 'mean': 10.0, 'median': 10.0, 'std': 0.0}"),
                ("([],)", "{'count': 0, 'mean': None, 'median': None, 'std': None}"),
                ("([3, 1, 2],)", "{'count': 3, 'mean': 2.0, 'median': 2.0, 'std': 0.82}"),
                ("([88, 92, 65, 40, 78],)", "{'count': 5, 'mean': 72.6, 'median': 78.0, 'std': 18.78}"),
            ],
            [
                "Sort a copy for the median: the middle index is `n // 2`; for even `n`, average indices `n // 2 - 1` and `n // 2`.",
                "Population std = `(sum((x - mean) ** 2 for x in values) / n) ** 0.5`.",
            ],
            '''
            def summary(values):
                """Return count, mean, median and population std (rounded to 2 places)."""
                n = len(values)
                if n == 0:
                    return {"count": 0, "mean": None, "median": None, "std": None}
                mean = sum(values) / n
                s = sorted(values)
                mid = n // 2
                median = s[mid] if n % 2 else (s[mid - 1] + s[mid]) / 2
                std = (sum((x - mean) ** 2 for x in values) / n) ** 0.5   # ddof = 0
                return {"count": n, "mean": round(mean, 2), "median": round(float(median), 2), "std": round(std, 2)}
            ''',
        ),
    ],
    [
        "Writing a loop over a NumPy array? Ask me how to do it with one vectorised line.",
        "Confused by loc and iloc? Show me what you want to select and I'll hint which to use.",
        "Got a p-value? Ask me how to explain it in one honest sentence.",
        "Your std doesn't match Pandas? I can nudge you toward the ddof difference.",
    ],
)
