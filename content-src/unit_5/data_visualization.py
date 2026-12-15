"""Unit V, topic 24: Data visualisation (Matplotlib, Seaborn, Plotly)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    5,
    theory(
        """
        A good chart shows in one glance what a table of numbers hides. **Matplotlib** is Python's core plotting library (and it runs right here in your browser), **Seaborn** builds beautiful statistical charts on top of it, and **Plotly** makes interactive charts you can hover over and zoom. You'll also learn which chart to pick for which question.
        """,
        [
            sec(
                "Matplotlib basics: figure, axes and plot types",
                """
                Matplotlib draws on a **figure** (the whole image) that contains one or more **axes** (individual plots). The recommended style is:

                `fig, ax = plt.subplots()` then call methods on `ax`.

                The four everyday chart types:

                - `ax.plot(x, y)`: a **line** chart for trends over time (monthly sales)
                - `ax.bar(categories, values)`: a **bar** chart to compare categories (marks per subject)
                - `ax.scatter(x, y)`: a **scatter** plot for the relationship between two numbers (hours studied vs marks)
                - `ax.hist(values, bins=5)`: a **histogram** for the distribution of one variable (how marks are spread)

                Finish with `plt.show()`. In PyLearn's browser editor the figure appears as an image under the output; on your PC it opens in a window.
                """,
                """
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots()
                ax.plot(["Jan", "Feb", "Mar"], [120, 150, 90], marker="o")
                plt.show()
                """,
            ),
            sec(
                "Labels, titles, legends and subplots",
                """
                A chart without labels is a puzzle. Always add:

                - `ax.set_title("Monthly sales 2026")`
                - `ax.set_xlabel("Month")` and `ax.set_ylabel("Sales (Rs thousand)")`
                - `ax.legend()` when you draw several series, giving each a `label="..."`
                - `ax.grid(alpha=0.3)` for light gridlines that help reading values

                **Subplots** put several charts in one figure: `fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.5))` creates one row with two plots side by side. `fig.tight_layout()` stops labels from overlapping, and `fig.savefig("chart.png", dpi=150)` saves the figure as an image file for reports.

                Colours can be set with names (`"orange"`), hex codes or colour maps, but keep the palette simple and consistent.
                """,
                """
                fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.5))
                ax1.plot(months, sales, label="2026")
                ax1.set_title("Sales trend"); ax1.legend()
                ax2.bar(months, sales, color="orange")
                fig.tight_layout()
                """,
            ),
            sec(
                "Seaborn: statistical charts with less code",
                """
                **Seaborn** works directly with Pandas DataFrames and produces attractive statistical charts in one line:

                - `sns.histplot(data=df, x="marks", kde=True)`: a histogram with a smooth density curve
                - `sns.boxplot(data=df, x="class", y="marks")`: compares distributions; the box shows the middle 50%, the line the median and the dots outliers
                - `sns.heatmap(df.corr(), annot=True)`: shows a correlation matrix as coloured cells
                - `sns.scatterplot(...)` and `sns.barplot(...)`, which automatically add averages and confidence intervals

                Seaborn draws onto Matplotlib axes, so all the Matplotlib labelling methods still work. In the browser it would have to be downloaded with `micropip` (slow), so PyLearn shows its real output as a saved image instead.
                """,
                """
                import seaborn as sns
                sns.boxplot(data=df, x="class", y="marks")
                sns.heatmap(df[["maths", "science", "english"]].corr(), annot=True)
                """,
            ),
            sec(
                "Plotly Express: interactive charts",
                """
                **Plotly** creates interactive charts: hover to see exact values, drag to zoom, click legend items to hide series. **Plotly Express** (`import plotly.express as px`) makes most charts in one call:

                - `px.bar(df, x="city", y="sales", color="year", barmode="group")`
                - `px.line(df, x="month", y="users")`
                - `px.scatter(df, x="hours", y="marks", trendline="ols")`

                `fig.show()` opens the chart in a browser tab (or inline in Jupyter/Colab), and `fig.write_html("chart.html")` saves a standalone interactive page you can share. Plotly is ideal for dashboards and presentations; Matplotlib is better for static images in reports and papers. Here you see a static picture of the chart; open the Colab notebook to play with the interactive version.
                """,
                """
                import plotly.express as px
                fig = px.bar(df, x="city", y="sales", title="Sales by city")
                fig.show()                      # interactive in Colab / browser
                fig.write_html("sales.html")    # shareable file
                """,
            ),
            sec(
                "Choosing the right chart",
                """
                Start from the **question**, not the chart type:

                | Question | Chart |
                |---|---|
                | How does something change over time? | line |
                | Which category is biggest? | bar (sorted) |
                | How are values spread out? | histogram or box plot |
                | Are two numbers related? | scatter |
                | How strongly are many variables related? | heatmap of correlations |
                | What share does each part have? | bar (pie only for 2-4 parts) |

                Good habits: start bar charts at zero, label axes with units, avoid 3D effects, use one highlight colour to draw attention, and keep titles that state the takeaway ("Class A scored 22 marks higher").
                """,
                """
                # trend      -> ax.plot
                # compare    -> ax.bar
                # spread     -> ax.hist / sns.boxplot
                # relation   -> ax.scatter
                # many pairs -> sns.heatmap(df.corr())
                """,
            ),
        ],
        [
            "Create plots with `fig, ax = plt.subplots()` and call methods on `ax`.",
            "Line for trends, bar for comparisons, scatter for relationships, histogram for distributions.",
            "Always add a title and axis labels (with units); add a legend for several series.",
            "`plt.subplots(1, 2)` puts charts side by side; `tight_layout()` fixes overlaps.",
            "Seaborn makes statistical charts (histplot, boxplot, heatmap) from DataFrames in one line.",
            "Plotly Express builds interactive charts; `write_html` saves a shareable page.",
            "Pick the chart from the question you want to answer.",
        ],
        [
            "Leaving axes unlabelled, so readers can't tell what the numbers mean.",
            "Using a line chart for unordered categories; use a bar chart.",
            "Starting a bar chart's y-axis above zero, which exaggerates differences.",
            "Using a pie chart with many slices that are impossible to compare.",
            "Forgetting `plt.show()` (or `savefig`), so the chart never appears.",
        ],
    ),
    [
        ex(
            "Line and bar charts with subplots",
            '''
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
            ''',
            """
            `plt.subplots(1, 2)` creates one figure with two axes side by side. The line chart (left) shows the trend over time, with markers, labels, a legend and light gridlines; the bar chart (right) makes month-to-month comparison easy. `tight_layout()` prevents overlapping labels, and the chart appears below the output when you press Run.
            """,
        ),
        ex(
            "Scatter plot and histogram",
            '''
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
            ''',
            """
            The scatter plot shows that more hours go with higher marks, and the correlation coefficient (close to 1) confirms a strong positive relationship. The histogram groups the marks into 5 bins to show how they're distributed. Remember: correlation shows association, not proof that studying longer *caused* the higher marks.
            """,
        ),
        ex(
            "Seaborn: histogram, box plot and heatmap",
            '''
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
            ''',
            """
            `histplot` with `hue="class"` overlays both classes' distributions, `boxplot` compares their medians and spreads at a glance, and `heatmap` colours the correlation matrix, showing that maths and science marks move together much more than either does with English. Seaborn isn't available in the browser editor, so this is the real output from running it in Python.
            """,
            runnable=False,
            local=True,
            image=True,
        ),
        ex(
            "Plotly Express: an interactive bar chart",
            '''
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
            ''',
            """
            `px.bar` with `color="year"` and `barmode="group"` draws the two years side by side for each city, and `text=` prints the values on the bars. In Colab or on your PC you can hover over each bar and zoom; here you see a static picture of the same chart. The pivot table below computes each city's growth: Pune grew fastest, by about 24%.
            """,
            runnable=False,
            local=True,
            image=True,
        ),
    ],
    [
        mcq(
            "Which chart best shows how monthly sales changed over a year?",
            ["Line chart", "Pie chart", "Histogram", "Heatmap"],
            "Line chart",
            "A line chart connects points in time order, which makes trends easy to see.",
        ),
        mcq(
            "What does a histogram show?",
            [
                "How the values of one variable are distributed",
                "The relationship between two variables",
                "Each category's share of a whole",
                "Values over time",
            ],
            "How the values of one variable are distributed",
            "A histogram groups values into bins and shows how many fall into each, revealing the shape of the distribution.",
        ),
        mcq(
            "In a box plot, what does the line inside the box mark?",
            ["The median", "The mean", "The maximum", "The standard deviation"],
            "The median",
            "The box spans the middle 50% of values (25th to 75th percentile) and the line inside is the median.",
        ),
        mcq(
            "What is the main advantage of Plotly over Matplotlib?",
            ["Interactive charts with hover, zoom and pan", "It needs no data", "It only makes pie charts", "It is part of the standard library"],
            "Interactive charts with hover, zoom and pan",
            "Plotly charts are interactive in browsers and notebooks; Matplotlib mainly produces static images.",
        ),
        out(
            "Matplotlib aside, a bar chart is just categories and values. What does this print?",
            '''
            subjects = ["Maths", "Science", "English"]
            marks = [88, 92, 75]
            best = subjects[marks.index(max(marks))]
            print(best, sorted(zip(marks, subjects))[0][1])
            ''',
            "The highest mark (92) belongs to Science, and sorting the (mark, subject) pairs puts the lowest, English, first.",
        ),
        out(
            "Histogram bins count values in ranges. What is printed?",
            '''
            marks = [35, 42, 58, 61, 67, 74, 79, 88, 93]
            bins = {"0-49": 0, "50-74": 0, "75-100": 0}
            for m in marks:
                key = "0-49" if m < 50 else "50-74" if m < 75 else "75-100"
                bins[key] += 1
            print(bins)
            ''',
            "Two marks are below 50, four are from 50 to 74 (58, 61, 67, 74), and three are 75 or above.",
        ),
        out(
            "What does this print?",
            '''
            import numpy as np
            x = np.array([1, 2, 3, 4, 5])
            y = 2 * x + 1
            print(round(float(np.corrcoef(x, y)[0, 1]), 2), y.tolist())
            ''',
            "y is an exact straight-line function of x, so the correlation is a perfect 1.0. The y values are 3, 5, 7, 9, 11.",
        ),
        fill(
            "Fill in the method that sets the chart's title.",
            '''
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.plot([1, 2, 3], [4, 6, 5])
            ax.____("Weekly steps (thousands)")
            ''',
            "set_title",
            "On an axes object, `set_title`, `set_xlabel` and `set_ylabel` label the chart.",
        ),
        fill(
            "Fill in the Matplotlib method that draws a bar chart.",
            '''
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            ax.____(["Tea", "Coffee", "Juice"], [45, 30, 25])
            ''',
            "bar",
            "`ax.bar(categories, values)` draws vertical bars, the standard way to compare categories.",
        ),
        fill(
            "Fill in the call that creates one figure with two plots side by side.",
            '''
            import matplotlib.pyplot as plt
            fig, (left, right) = plt.____(1, 2)
            left.plot([1, 2], [3, 4])
            right.bar(["a", "b"], [5, 2])
            ''',
            "subplots",
            "`plt.subplots(rows, cols)` returns a figure and an array of axes, here one row with two plots.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between a figure and axes in Matplotlib?",
            """
            - The **figure** is the whole canvas or image, which can hold several plots.
            - An **axes** is a single plot inside the figure, with its own x-axis, y-axis, title and data.

            ```python
            fig, (ax1, ax2) = plt.subplots(1, 2)   # 1 figure, 2 axes
            ax1.plot(x, y)
            fig.savefig("report.png")
            ```

            The object-oriented style (`fig, ax = plt.subplots()`) is preferred over the global `plt.plot()` style for anything beyond quick experiments.

            💡 Interview tip: recommending the object-oriented API shows you write maintainable plotting code.
            """,
        ),
        iv(
            "basic",
            "How do you choose between a bar chart and a histogram?",
            """
            - A **bar chart** compares **categories** (cities, subjects, products). Bars have gaps and the order can be anything, often sorted by value.
            - A **histogram** shows the **distribution of one numeric variable** split into ranges (bins). Bars touch, because the bins are continuous ranges.

            "Average marks per subject" is a bar chart; "how many students scored 40-50, 50-60, ..." is a histogram.

            💡 Interview tip: the "gaps vs touching bars" detail makes the difference visual and memorable.
            """,
        ),
        iv(
            "basic",
            "What is Seaborn and how is it related to Matplotlib?",
            """
            **Seaborn** is a statistical visualisation library built **on top of Matplotlib**. It works directly with Pandas DataFrames, has attractive default themes and makes complex statistical charts (box plots, violin plots, heatmaps, pair plots, regression plots) in a single call. Because it draws onto Matplotlib axes, you can still customise with Matplotlib methods such as `ax.set_title()` or `plt.savefig()`.

            💡 Interview tip: say "Seaborn for quick statistical insight, Matplotlib for fine-grained control".
            """,
        ),
        iv(
            "basic",
            "When would you use Plotly instead of Matplotlib?",
            """
            Use **Plotly** when users need **interactivity**: hovering for exact values, zooming into time series, toggling series in the legend, or embedding charts in web dashboards (Dash, Streamlit). Use **Matplotlib** (or Seaborn) for static, publication-quality images in reports, papers and PDFs, where interactivity doesn't help and file size matters.

            💡 Interview tip: mentioning Dash or Streamlit shows awareness of how Plotly is used in real dashboards.
            """,
        ),
        iv(
            "intermediate",
            "What does a box plot show and how do you read outliers from it?",
            """
            A box plot summarises a distribution with five numbers: minimum, **Q1** (25th percentile), **median**, **Q3** (75th percentile) and maximum. The box spans Q1 to Q3, which is the **interquartile range (IQR)**. Whiskers usually extend to the furthest points within **1.5 × IQR** of the box; points beyond that are drawn individually as **outliers**.

            Comparing boxes side by side shows differences in centre and spread between groups at a glance.

            💡 Interview tip: stating the 1.5 × IQR rule is the precise detail interviewers want.
            """,
        ),
        iv(
            "intermediate",
            "How do you visualise correlations between many variables?",
            """
            Compute the correlation matrix with Pandas and draw it as a **heatmap**:

            ```python
            corr = df[["maths", "science", "english"]].corr()
            sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
            ```

            Values range from -1 (strong negative) to +1 (strong positive). For a few variables, a **pair plot** (`sns.pairplot(df)`) shows every scatter plot at once. Remember that correlation only measures linear relationships.

            💡 Interview tip: setting `vmin=-1, vmax=1` keeps colours comparable; mention it to show attention to detail.
            """,
        ),
        iv(
            "intermediate",
            "What makes a chart misleading?",
            """
            - A **truncated y-axis** on bar charts that exaggerates small differences
            - **Inconsistent scales** across side-by-side charts
            - **3D effects** and pie charts that distort areas and angles
            - **Cherry-picked time ranges** that hide the full trend
            - **Dual y-axes** that suggest relationships which aren't there
            - **Missing labels or units**

            A good chart lets readers compare correctly in a few seconds.

            💡 Interview tip: giving one concrete fix for each problem shows you'd catch it in a review.
            """,
        ),
        iv(
            "intermediate",
            "How do you save a Matplotlib chart for a report?",
            """
            Use `fig.savefig()` **before** `plt.show()` (show may clear the figure):

            ```python
            fig.savefig("sales.png", dpi=150, bbox_inches="tight")
            fig.savefig("sales.pdf")          # vector format for print
            ```

            `dpi` controls resolution, `bbox_inches="tight"` trims extra whitespace, and the file extension picks the format (PNG for slides, SVG or PDF for sharp printing). Call `plt.close(fig)` in scripts that create many figures to free memory.

            💡 Interview tip: the "savefig before show" ordering is a classic gotcha worth mentioning.
            """,
        ),
        iv(
            "advanced",
            "How would you plot a very large dataset (millions of points) efficiently?",
            """
            - **Aggregate first**: plot daily or monthly totals, or binned counts, instead of raw points.
            - Use **density plots**: `ax.hexbin`, 2D histograms or `sns.kdeplot` rather than millions of scatter dots.
            - **Sample** a representative subset for scatter plots.
            - Use tools built for scale: **Datashader**, Plotly with WebGL (`render_mode="webgl"`), or downsampled interactive charts.

            Overplotting millions of points is slow and also unreadable.

            💡 Interview tip: naming Datashader or hexbin shows experience beyond textbook datasets.
            """,
        ),
        iv(
            "advanced",
            "What is the grammar of graphics and how does it relate to these libraries?",
            """
            The **grammar of graphics** describes any chart as layers: **data**, **aesthetic mappings** (which column maps to x, y, colour, size), **geometries** (points, bars, lines), **statistics** (counts, smoothing), **scales**, **coordinates** and **facets**.

            Seaborn's and Plotly Express's `x=`, `y=`, `hue=`/`color=` and `col=` arguments follow this idea, as does `plotnine` (a Python port of R's ggplot2). Thinking in mappings rather than drawing commands makes complex charts quick to build.

            💡 Interview tip: mentioning ggplot2/plotnine shows breadth across the data-science ecosystem.
            """,
        ),
    ],
    [
        prob(
            "viz-histogram-bins",
            "Count values into bins",
            "easy",
            """
            Before drawing a histogram, the data is counted into bins. Write `bin_counts(values, width)` that counts how many values fall into each range `[0, width)`, `[width, 2*width)`, ... and returns a dictionary `{bin_start: count}` containing only bins that have values, with keys in increasing order.

            **Example:** `bin_counts([3, 7, 12, 15, 18], 10)` returns `{0: 2, 10: 3}`.
            """,
            "bin_counts",
            '''
            def bin_counts(values, width):
                """Return {bin_start: count} for bins of the given width."""
                return {}
            ''',
            [
                ("([3, 7, 12, 15, 18], 10)", "{0: 2, 10: 3}"),
                ("([55, 61, 67, 72, 88, 91], 20)", "{40: 1, 60: 3, 80: 2}"),
                ("([], 5)", "{}"),
                ("([0, 5, 10], 5)", "{0: 1, 5: 1, 10: 1}"),
                ("([99, 100, 100], 50)", "{50: 1, 100: 2}"),
            ],
            [
                "The start of a value's bin is `(v // width) * width`.",
                "Count with a dictionary, then build the result sorted by key: `dict(sorted(counts.items()))`.",
            ],
            '''
            def bin_counts(values, width):
                """Return {bin_start: count} for bins of the given width."""
                counts = {}
                for v in values:
                    start = (v // width) * width           # left edge of v's bin
                    counts[start] = counts.get(start, 0) + 1
                return dict(sorted(counts.items()))
            ''',
        ),
        prob(
            "viz-percent-share",
            "Percentage shares for a chart",
            "medium",
            """
            Write `percent_shares(labels, values)` that returns a list of `(label, percent)` tuples, where `percent` is each value's share of the total rounded to 1 decimal, sorted from largest share to smallest (ties keep the original order). If the total is 0, every percent is `0.0`.

            This is the data behind a sorted bar chart (or a small pie chart).

            **Example:** `percent_shares(["Tea", "Coffee", "Juice"], [45, 30, 25])` returns `[("Tea", 45.0), ("Coffee", 30.0), ("Juice", 25.0)]`.
            """,
            "percent_shares",
            '''
            def percent_shares(labels, values):
                """Return (label, percent of total) pairs, largest first."""
                return list(zip(labels, values))
            ''',
            [
                ("(['Tea', 'Coffee', 'Juice'], [45, 30, 25])", "[('Tea', 45.0), ('Coffee', 30.0), ('Juice', 25.0)]"),
                ("(['A', 'B'], [1, 3])", "[('B', 75.0), ('A', 25.0)]"),
                ("([], [])", "[]"),
                ("(['x', 'y'], [0, 0])", "[('x', 0.0), ('y', 0.0)]"),
                ("(['P', 'Q', 'R'], [1, 1, 1])", "[('P', 33.3), ('Q', 33.3), ('R', 33.3)]"),
            ],
            [
                "Compute `total = sum(values)` once and guard against zero.",
                "`sorted(pairs, key=lambda p: p[1], reverse=True)` is stable, so ties keep their order.",
            ],
            '''
            def percent_shares(labels, values):
                """Return (label, percent of total) pairs, largest first."""
                total = sum(values)
                pairs = [(label, round(v / total * 100, 1) if total else 0.0) for label, v in zip(labels, values)]
                return sorted(pairs, key=lambda p: p[1], reverse=True)   # stable sort keeps ties in order
            ''',
        ),
        prob(
            "viz-box-stats",
            "Box plot statistics",
            "hard",
            """
            Write `box_stats(values)` that returns the numbers a box plot draws: a dictionary with `q1`, `median`, `q3`, `iqr` and `outliers` (a sorted list of values below `q1 - 1.5*iqr` or above `q3 + 1.5*iqr`).

            Compute quartiles as the **median of the lower half** and the **median of the upper half** of the sorted values (excluding the middle value when the count is odd). Round `q1`, `median`, `q3` and `iqr` to 2 places. Assume at least 4 values.

            **Example:** `box_stats([1, 2, 3, 4, 5, 6, 7, 8, 30])` returns `{"q1": 2.5, "median": 5, "q3": 7.5, "iqr": 5.0, "outliers": [30]}`.
            """,
            "box_stats",
            '''
            def box_stats(values):
                """Return q1, median, q3, iqr and outliers for a box plot."""
                return {"q1": 0, "median": 0, "q3": 0, "iqr": 0, "outliers": []}
            ''',
            [
                ("([1, 2, 3, 4, 5, 6, 7, 8, 30],)", "{'q1': 2.5, 'median': 5, 'q3': 7.5, 'iqr': 5.0, 'outliers': [30]}"),
                ("([10, 20, 30, 40],)", "{'q1': 15.0, 'median': 25.0, 'q3': 35.0, 'iqr': 20.0, 'outliers': []}"),
                ("([5, 5, 5, 5],)", "{'q1': 5.0, 'median': 5.0, 'q3': 5.0, 'iqr': 0.0, 'outliers': []}"),
                ("([-50, 48, 52, 55, 58, 61, 63],)", "{'q1': 48, 'median': 55, 'q3': 61, 'iqr': 13, 'outliers': [-50]}"),
                ("([72, 58, 66, 70, 61, 75, 140, 2],)", "{'q1': 59.5, 'median': 68.0, 'q3': 73.5, 'iqr': 14.0, 'outliers': [2, 140]}"),
            ],
            [
                "Write a small `median(sorted_list)` helper; split the sorted list into `s[:n // 2]` and `s[(n + 1) // 2:]` for the halves.",
                "Outliers are values outside `[q1 - 1.5 * iqr, q3 + 1.5 * iqr]`.",
            ],
            '''
            def box_stats(values):
                """Return q1, median, q3, iqr and outliers for a box plot."""

                def median(s):
                    mid = len(s) // 2
                    return s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2

                s = sorted(values)
                n = len(s)
                lower, upper = s[: n // 2], s[(n + 1) // 2 :]   # halves without the middle value
                q1, med, q3 = median(lower), median(s), median(upper)
                iqr = q3 - q1
                low_fence, high_fence = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                outliers = [v for v in s if v < low_fence or v > high_fence]
                return {"q1": round(q1, 2), "median": round(med, 2), "q3": round(q3, 2), "iqr": round(iqr, 2), "outliers": outliers}
            ''',
        ),
    ],
    [
        "Not sure which chart fits your data? Tell me the question you want to answer.",
        "Chart labels overlapping? Ask me about `tight_layout()`.",
        "Confused by a box plot? I'll walk you through what each part means.",
        "Want an interactive chart? Ask me how Plotly differs from Matplotlib.",
    ],
)
