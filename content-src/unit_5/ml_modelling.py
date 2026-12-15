"""Unit V, topic 25: Machine-learning modelling (scikit-learn, XGBoost, ELI5)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    5,
    theory(
        """
        **Machine learning (ML)** lets a program learn patterns from examples instead of following hand-written rules: predict a flat's price from its size, or a flower's species from its petal measurements. **scikit-learn** is the standard Python ML library and it runs in your browser here. You'll follow the full workflow, compare three models, measure them properly, and see how **XGBoost** and **ELI5** fit in.
        """,
        [
            sec(
                "The ML workflow",
                """
                Almost every ML project follows the same steps:

                1. **Collect and clean data**: rows are examples, columns are **features** (`X`), and the answer you want to predict is the **target** (`y`).
                2. **Split** into a training set and a test set.
                3. **Choose a model** and **train** it: `model.fit(X_train, y_train)`.
                4. **Predict** on unseen data: `model.predict(X_test)`.
                5. **Evaluate** with a suitable metric: accuracy, precision, recall or error.
                6. **Improve** by trying other models, tuning settings or engineering better features, then deploy.

                **Regression** predicts a number (price, marks). **Classification** predicts a category (pass/fail, spam/not spam, flower species). scikit-learn gives every model the same `fit`/`predict` interface, so swapping models is a one-line change.
                """,
                """
                from sklearn.model_selection import train_test_split
                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
                model.fit(X_train, y_train)
                predictions = model.predict(X_test)
                """,
                """
                flowchart LR
                    A[Data: X features, y target] --> B[Train/test split]
                    B --> C[fit on training set]
                    C --> D[predict on test set]
                    D --> E[Evaluate: accuracy, error]
                    E --> F{Good enough?}
                    F -- No --> C
                    F -- Yes --> G[Deploy]
                """,
            ),
            sec(
                "Train/test split and overfitting",
                """
                A model must be judged on data it has **never seen**. If you test on the training data, a model can simply memorise the answers and look perfect while failing on new data. That is **overfitting**.

                `train_test_split(X, y, test_size=0.25, random_state=42)` holds back 25% of rows for testing. `random_state` makes the split repeatable, and `stratify=y` keeps the class proportions the same in both parts.

                Signs and fixes:

                - **Overfitting**: high training score, much lower test score. Use a simpler model, more data or regularisation, or limit tree depth.
                - **Underfitting**: low scores on both. Use a more flexible model or better features.

                This balance is the **bias-variance trade-off**. **Cross-validation** (`cross_val_score`) repeats the split several times for a more reliable estimate.
                """,
                """
                from sklearn.tree import DecisionTreeClassifier
                deep = DecisionTreeClassifier(random_state=0).fit(X_train, y_train)
                print(deep.score(X_train, y_train), deep.score(X_test, y_test))  # 1.0 vs lower = overfit
                """,
            ),
            sec(
                "Three classic models",
                """
                - **LinearRegression** fits a straight line (or plane) to predict a number: `price = a + b1 × size + b2 × rooms`. Its coefficients show how much each feature moves the prediction.
                - **LogisticRegression** is, despite its name, a **classifier**. It estimates the probability of each class (`predict_proba`) and picks the most likely one. It's fast and interpretable, and a strong baseline.
                - **DecisionTreeClassifier** learns a flowchart of yes/no questions ("petal length < 2.45 cm?"). Easy to explain, but deep trees overfit; `max_depth` limits them.

                The **iris** dataset (150 flowers, 4 measurements, 3 species) is built into scikit-learn (`load_iris()`), which makes it ideal for practice. Many models also benefit from **feature scaling** (`StandardScaler`), so that features measured in large units don't dominate.
                """,
                """
                from sklearn.linear_model import LinearRegression, LogisticRegression
                from sklearn.tree import DecisionTreeClassifier
                for model in [LogisticRegression(max_iter=500), DecisionTreeClassifier(max_depth=3)]:
                    model.fit(X_train, y_train)
                    print(type(model).__name__, model.score(X_test, y_test))
                """,
            ),
            sec(
                "Evaluating classifiers: accuracy and the confusion matrix",
                """
                **Accuracy** = correct predictions ÷ all predictions. It's misleading when classes are imbalanced: a model that always says "not fraud" is 99% accurate if only 1% of transactions are fraud, yet it catches none.

                The **confusion matrix** shows, for each true class, how the predictions were distributed. For a yes/no problem it holds four counts: true positives, false positives, false negatives and true negatives. From those:

                - **Precision** = TP ÷ (TP + FP): of the items flagged as positive, how many really were. It matters when false alarms are costly (spam filters).
                - **Recall** = TP ÷ (TP + FN): of the real positives, how many were caught. It matters when misses are costly (disease screening).
                - **F1** is the harmonic mean of precision and recall.

                `classification_report` prints them all per class.
                """,
                """
                from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
                accuracy_score(y_test, predictions)
                confusion_matrix(y_test, predictions)
                print(classification_report(y_test, predictions))
                """,
            ),
            sec(
                "XGBoost and ELI5",
                """
                **XGBoost** ("extreme gradient boosting") builds hundreds of small decision trees **one after another**, each one correcting the errors of the trees before it. It's a favourite in Kaggle competitions and industry for tabular data (credit scoring, churn prediction), and its `XGBClassifier` follows the familiar `fit`/`predict` interface.

                Powerful models can feel like black boxes. **ELI5** ("Explain Like I'm 5") explains them: **permutation importance** shuffles one feature at a time and measures how much the score drops. A big drop means the model relies on that feature heavily. scikit-learn has the same idea built in as `sklearn.inspection.permutation_importance`.

                Neither XGBoost nor ELI5 runs in the browser, so PyLearn shows their real output from running the code locally, with a Colab notebook to try them yourself.
                """,
                """
                from xgboost import XGBClassifier
                model = XGBClassifier(n_estimators=100, max_depth=3, learning_rate=0.1)
                model.fit(X_train, y_train)

                import eli5
                from eli5.sklearn import PermutationImportance
                perm = PermutationImportance(model, random_state=1).fit(X_test, y_test)
                """,
            ),
        ],
        [
            "ML learns patterns from examples: features `X` predict a target `y`.",
            "Regression predicts numbers; classification predicts categories.",
            "Always evaluate on a held-out test set (`train_test_split`) to detect overfitting.",
            "Every scikit-learn model uses `fit(X, y)`, then `predict(X)` and `score(X, y)`.",
            "Accuracy can mislead on imbalanced data; check the confusion matrix, precision and recall.",
            "XGBoost chains many small trees, each fixing the last one's errors.",
            "Permutation importance (ELI5) shows which features a model relies on.",
        ],
        [
            "Evaluating on the training data, which hides overfitting.",
            "Using accuracy alone on an imbalanced dataset.",
            "Scaling or transforming using the whole dataset before splitting, which leaks test information into training.",
            "Treating LogisticRegression as a regression model; it's a classifier.",
            "Forgetting `random_state`, so results change every run and can't be reproduced.",
        ],
    ),
    [
        ex(
            "Linear regression: predicting flat prices",
            '''
            import numpy as np
            from sklearn.linear_model import LinearRegression

            # size in square feet, number of bedrooms -> price in Rs lakh
            X = np.array([[650, 1], [800, 2], [950, 2], [1100, 2], [1200, 3], [1500, 3], [1800, 4]])
            y = np.array([45, 58, 66, 74, 85, 102, 125])

            model = LinearRegression()
            model.fit(X, y)

            print("Rs lakh per extra sq ft:", round(float(model.coef_[0]), 4))
            print("Rs lakh per extra bedroom:", round(float(model.coef_[1]), 2))
            print("Intercept:", round(float(model.intercept_), 2))
            new_flat = np.array([[1000, 2]])
            print("Predicted price of a 1000 sq ft, 2 BHK flat:", round(float(model.predict(new_flat)[0]), 1), "lakh")
            print("R-squared on training data:", round(model.score(X, y), 4))
            ''',
            """
            Each row of `X` is one flat (size and bedrooms) and `y` holds the prices. `fit` finds the coefficients of the best-fitting plane, which say how much each feature adds to the price. `predict` then estimates the price of a new flat. With only 7 rows we score on the training data here; real projects always use a separate test set.
            """,
        ),
        ex(
            "Classifying iris flowers: three models compared",
            '''
            from sklearn.datasets import load_iris
            from sklearn.linear_model import LogisticRegression
            from sklearn.model_selection import train_test_split
            from sklearn.tree import DecisionTreeClassifier

            iris = load_iris()
            X_train, X_test, y_train, y_test = train_test_split(
                iris.data, iris.target, test_size=0.3, random_state=42, stratify=iris.target)
            print("Training rows:", len(X_train), "| Test rows:", len(X_test))

            models = {
                "Logistic regression": LogisticRegression(max_iter=500),
                "Decision tree (depth 2)": DecisionTreeClassifier(max_depth=2, random_state=0),
                "Decision tree (no limit)": DecisionTreeClassifier(random_state=0),
            }
            for name, model in models.items():
                model.fit(X_train, y_train)
                train_acc = model.score(X_train, y_train)
                test_acc = model.score(X_test, y_test)
                print(f"{name:<26} train {train_acc:.3f}  test {test_acc:.3f}")
            ''',
            """
            The iris data is split 70/30 with `stratify` so every species appears in both parts. Each model is trained on the same rows and scored on the unseen test rows. The unlimited tree is perfect on its training data and, on this easy dataset, also scores best on the test set, while the depth-2 tree is a little too simple. With only 45 test flowers, a difference of 0.022 is just one flower, so cross-validation would be the fairer comparison.
            """,
        ),
        ex(
            "Accuracy and the confusion matrix",
            '''
            from sklearn.datasets import load_iris
            from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
            from sklearn.model_selection import train_test_split
            from sklearn.tree import DecisionTreeClassifier

            iris = load_iris()
            X_train, X_test, y_train, y_test = train_test_split(
                iris.data, iris.target, test_size=0.3, random_state=7, stratify=iris.target)
            model = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X_train, y_train)
            pred = model.predict(X_test)

            print("Accuracy:", round(accuracy_score(y_test, pred), 3))
            print("Confusion matrix (rows = true, columns = predicted):")
            print(confusion_matrix(y_test, pred))
            print(classification_report(y_test, pred, target_names=iris.target_names, digits=2))
            ''',
            """
            The confusion matrix has one row per true species and one column per predicted species, so the diagonal holds the correct predictions and anything off it is a mistake. Setosa is always identified correctly; the few errors are between versicolor and virginica, which have similar measurements. The report adds precision, recall and F1 for each species.
            """,
        ),
        ex(
            "XGBoost and ELI5 permutation importance",
            '''
            import eli5
            from eli5.sklearn import PermutationImportance
            from sklearn.datasets import load_iris
            from sklearn.model_selection import train_test_split
            from xgboost import XGBClassifier

            iris = load_iris()
            X_train, X_test, y_train, y_test = train_test_split(
                iris.data, iris.target, test_size=0.3, random_state=42, stratify=iris.target)

            model = XGBClassifier(n_estimators=100, max_depth=3, learning_rate=0.1, random_state=0)
            model.fit(X_train, y_train)
            print("XGBoost test accuracy:", round(model.score(X_test, y_test), 3))

            perm = PermutationImportance(model, random_state=1, n_iter=10).fit(X_test, y_test)
            ranked = sorted(zip(iris.feature_names, perm.feature_importances_), key=lambda p: -p[1])
            for name, score in ranked:
                print(f"{name:<20} importance {score:.3f}")
            print(eli5.format_as_text(eli5.explain_weights(perm, feature_names=iris.feature_names), show=["feature_importances"]))
            ''',
            """
            `XGBClassifier` trains 100 small trees in sequence and reaches high accuracy. `PermutationImportance` shuffles each feature 10 times on the test set and records how much the accuracy drops: the petal measurements matter far more than the sepal ones. XGBoost and ELI5 can't run in the browser, so this is the real output from running it locally; open the Colab notebook to try it yourself.
            """,
            runnable=False,
            local=True,
        ),
    ],
    [
        mcq(
            "Why do we keep a separate test set?",
            [
                "To measure how well the model works on data it hasn't seen",
                "To make training faster",
                "Because scikit-learn requires two datasets",
                "To increase the training accuracy",
            ],
            "To measure how well the model works on data it hasn't seen",
            "Scoring on training data rewards memorisation; a held-out test set shows how the model will perform on new data.",
        ),
        mcq(
            "A model scores 99% on training data but 70% on test data. What is the most likely problem?",
            ["Overfitting", "Underfitting", "Too little training data in the test set", "The data was scaled"],
            "Overfitting",
            "A large gap between training and test scores means the model memorised the training set instead of learning general patterns.",
        ),
        mcq(
            "Which model is a classifier despite its name?",
            ["LogisticRegression", "LinearRegression", "Ridge", "Lasso"],
            "LogisticRegression",
            "Logistic regression predicts class probabilities and picks a class; the other three predict continuous numbers.",
        ),
        mcq(
            "For cancer screening, missing a real case is very costly. Which metric matters most?",
            ["Recall", "Precision", "Accuracy", "R-squared"],
            "Recall",
            "Recall measures how many actual positives were caught. High recall means few missed cases (false negatives).",
        ),
        out(
            "What is printed?",
            '''
            y_true = [1, 0, 1, 1, 0, 1]
            y_pred = [1, 0, 0, 1, 1, 1]
            correct = sum(t == p for t, p in zip(y_true, y_pred))
            print(correct, round(correct / len(y_true), 2))
            ''',
            "Four of the six predictions match the true labels (positions 1, 2, 4 and 6), so the accuracy is 4/6 = 0.67.",
        ),
        out(
            "Count the confusion-matrix cells for class 1 (positive). What is printed?",
            '''
            y_true = [1, 0, 1, 1, 0, 0]
            y_pred = [1, 1, 0, 1, 0, 0]
            tp = sum(t == 1 and p == 1 for t, p in zip(y_true, y_pred))
            fp = sum(t == 0 and p == 1 for t, p in zip(y_true, y_pred))
            fn = sum(t == 1 and p == 0 for t, p in zip(y_true, y_pred))
            print(tp, fp, fn)
            ''',
            "Two positives were correctly found (TP = 2), one negative was wrongly flagged (FP = 1) and one positive was missed (FN = 1).",
        ),
        out(
            "What does this print?",
            '''
            from sklearn.linear_model import LinearRegression
            model = LinearRegression().fit([[1], [2], [3], [4]], [3, 5, 7, 9])
            print(round(float(model.coef_[0]), 2), round(float(model.intercept_), 2), round(float(model.predict([[10]])[0]), 1))
            ''',
            "The points lie exactly on y = 2x + 1, so the slope is 2.0, the intercept 1.0 and the prediction for x = 10 is 21.0.",
        ),
        fill(
            "Fill in the method that trains a scikit-learn model.",
            '''
            from sklearn.tree import DecisionTreeClassifier
            model = DecisionTreeClassifier(random_state=0)
            model.____([[0], [1], [2], [3]], [0, 0, 1, 1])
            print(model.predict([[2.5]]))
            ''',
            "fit",
            "`fit(X, y)` learns from the training data; afterwards `predict` can label new rows.",
        ),
        fill(
            "Fill in the function that splits the data into training and test sets.",
            '''
            from sklearn.model_selection import ____
            X_train, X_test, y_train, y_test = train_test_split(list(range(10)), list(range(10)), test_size=0.2, random_state=1)
            print(len(X_train), len(X_test))
            ''',
            "train_test_split",
            "`train_test_split` shuffles and splits the rows; with `test_size=0.2`, 8 rows train the model and 2 test it.",
        ),
        fill(
            "Fill in the function that compares predictions with the true labels.",
            '''
            from sklearn.metrics import ____
            print(accuracy_score([1, 0, 1, 1], [1, 0, 0, 1]))
            ''',
            "accuracy_score",
            "`accuracy_score(y_true, y_pred)` returns the fraction of correct predictions, here 3 out of 4 = 0.75.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between supervised and unsupervised learning?",
            """
            - **Supervised learning** trains on **labelled** examples (features plus the correct answer). Examples: predicting house prices (regression) and spam detection (classification).
            - **Unsupervised learning** finds structure in **unlabelled** data. Examples: customer segmentation with clustering (KMeans) and dimensionality reduction (PCA).

            There's also **reinforcement learning**, where an agent learns by trial and error from rewards (games, robotics).

            💡 Interview tip: give one business example of each; interviewers look for practical understanding.
            """,
        ),
        iv(
            "basic",
            "What is overfitting and how do you prevent it?",
            """
            **Overfitting** is when a model learns the training data too closely, including its noise, so it performs well on training data but poorly on new data. Prevention:

            - use more training data
            - choose simpler models or limit complexity (`max_depth`, fewer features)
            - apply **regularisation** (L1/L2 penalties, dropout in neural networks)
            - use **cross-validation** to detect it early
            - stop training early (for iterative models)

            💡 Interview tip: mention comparing training and validation scores; that's how you *detect* overfitting.
            """,
        ),
        iv(
            "basic",
            "Why do we split data into training and test sets?",
            """
            The goal of ML is to perform well on **new, unseen data**. Evaluating on the same data used for training rewards memorisation and hides overfitting. A held-out **test set** simulates future data and gives an honest estimate.

            Often a third **validation set** (or cross-validation) is used for tuning, so the test set stays untouched until the final evaluation. Typical splits are 70/30 or 80/20, with `stratify` for classification.

            💡 Interview tip: distinguishing validation from test sets shows you understand tuning without leakage.
            """,
        ),
        iv(
            "basic",
            "What is a confusion matrix?",
            """
            A table comparing **actual** classes (rows) with **predicted** classes (columns). For binary classification:

            |  | Predicted + | Predicted - |
            |---|---|---|
            | **Actual +** | TP | FN |
            | **Actual -** | FP | TN |

            From it you compute accuracy, precision, recall and F1. The off-diagonal cells show exactly which kinds of mistakes the model makes.

            💡 Interview tip: drawing the 2×2 table quickly and labelling FP/FN correctly is often the whole test.
            """,
        ),
        iv(
            "intermediate",
            "Explain precision vs recall with an example.",
            """
            - **Precision** = TP / (TP + FP): of everything flagged positive, how much was really positive?
            - **Recall** = TP / (TP + FN): of all real positives, how many did we catch?

            In a **spam filter**, high precision matters: you don't want real emails in spam. In **disease screening**, high recall matters: missing a sick patient is worse than a false alarm. There's usually a trade-off controlled by the decision threshold; **F1** balances both.

            💡 Interview tip: always tie the metric choice to the cost of each kind of mistake.
            """,
        ),
        iv(
            "intermediate",
            "What is the bias-variance trade-off?",
            """
            A model's error comes from:

            - **Bias**: error from overly simple assumptions, which causes **underfitting** (a straight line for curved data).
            - **Variance**: sensitivity to the particular training data, which causes **overfitting** (a very deep tree).

            Making a model more complex lowers bias but raises variance, and vice versa. The goal is the sweet spot with the lowest **total** error on new data, found with validation curves and cross-validation.

            💡 Interview tip: give one model for each extreme (linear vs deep tree); it makes the abstract idea concrete.
            """,
        ),
        iv(
            "intermediate",
            "Why do we scale features, and which models need it?",
            """
            Features on very different scales (salary in lakhs vs age in years) can dominate distance- and gradient-based models. **Scaling** puts them on comparable ranges:

            - **StandardScaler**: mean 0, standard deviation 1
            - **MinMaxScaler**: range 0 to 1

            Models that need it: KNN, SVM, logistic and linear regression with regularisation, neural networks, PCA and KMeans. **Tree-based models** (decision trees, random forests, XGBoost) don't, because they split on thresholds.

            Fit the scaler on the **training set only**, then transform both sets.

            💡 Interview tip: "fit on train only" (to avoid data leakage) is the detail that impresses.
            """,
        ),
        iv(
            "intermediate",
            "What is cross-validation?",
            """
            **k-fold cross-validation** splits the data into k parts (folds). The model is trained k times, each time holding out a different fold for testing, and the k scores are averaged:

            ```python
            from sklearn.model_selection import cross_val_score
            scores = cross_val_score(model, X, y, cv=5)
            print(scores.mean(), scores.std())
            ```

            It gives a more reliable estimate than a single split, uses all the data for both training and testing, and is used for hyperparameter tuning (`GridSearchCV`).

            💡 Interview tip: mention `StratifiedKFold` for imbalanced classes; it shows depth.
            """,
        ),
        iv(
            "advanced",
            "How does gradient boosting (XGBoost) differ from a random forest?",
            """
            - **Random forest** (bagging): trains many deep trees **independently** on random samples of rows and features, then averages their votes. It mainly **reduces variance** and is robust with little tuning.
            - **Gradient boosting** (XGBoost, LightGBM): trains shallow trees **sequentially**, each fitting the errors (gradients) of the current ensemble. It mainly **reduces bias** and often reaches higher accuracy, but needs careful tuning (learning rate, depth, number of trees) to avoid overfitting.

            XGBoost adds regularisation, handling of missing values and fast parallel tree building.

            💡 Interview tip: "bagging reduces variance, boosting reduces bias" is the crisp summary to give.
            """,
        ),
        iv(
            "advanced",
            "How do you explain a black-box model's predictions?",
            """
            - **Global** explanations (the whole model): permutation importance (ELI5, `sklearn.inspection`), tree feature importances and partial dependence plots.
            - **Local** explanations (one prediction): **SHAP** values (game-theory-based contributions of each feature) and **LIME** (fits a simple surrogate model around one example).

            Explanations help debug models, catch data leakage, build user trust and meet regulations, for example explaining why a loan application was rejected.

            💡 Interview tip: naming both SHAP and LIME, and the global/local split, signals senior-level awareness.
            """,
        ),
    ],
    [
        prob(
            "ml-accuracy",
            "Accuracy from predictions",
            "easy",
            """
            Write `accuracy(y_true, y_pred)` that returns the fraction of positions where the prediction equals the true label, rounded to 3 places. For empty lists return `0.0`.

            **Example:** `accuracy([1, 0, 1, 1], [1, 0, 0, 1])` returns `0.75`.
            """,
            "accuracy",
            '''
            def accuracy(y_true, y_pred):
                """Return the fraction of correct predictions (3 decimal places)."""
                return 0.0
            ''',
            [
                ("([1, 0, 1, 1], [1, 0, 0, 1])", "0.75"),
                ("(['cat', 'dog', 'cat'], ['cat', 'cat', 'cat'])", "0.667"),
                ("([], [])", "0.0"),
                ("([2, 2], [2, 2])", "1.0"),
                ("([0, 1, 2, 0, 1, 2], [1, 2, 0, 1, 2, 0])", "0.0"),
            ],
            [
                "`zip(y_true, y_pred)` pairs each true label with its prediction.",
                "`sum(t == p for t, p in ...)` counts the correct ones; divide by the length.",
            ],
            '''
            def accuracy(y_true, y_pred):
                """Return the fraction of correct predictions (3 decimal places)."""
                if not y_true:
                    return 0.0
                correct = sum(t == p for t, p in zip(y_true, y_pred))
                return round(correct / len(y_true), 3)
            ''',
        ),
        prob(
            "ml-confusion-counts",
            "Confusion counts, precision and recall",
            "medium",
            """
            Write `confusion_counts(y_true, y_pred, positive=1)` that returns a dictionary with `tp`, `fp`, `fn`, `tn`, plus `precision` and `recall` rounded to 3 places. If a denominator is 0, that metric is `0.0`.

            **Example:** `confusion_counts([1, 0, 1, 1, 0], [1, 1, 0, 1, 0])` returns `{"tp": 2, "fp": 1, "fn": 1, "tn": 1, "precision": 0.667, "recall": 0.667}`.
            """,
            "confusion_counts",
            '''
            def confusion_counts(y_true, y_pred, positive=1):
                """Return tp, fp, fn, tn, precision and recall for the positive class."""
                return {"tp": 0, "fp": 0, "fn": 0, "tn": 0, "precision": 0.0, "recall": 0.0}
            ''',
            [
                ("([1, 0, 1, 1, 0], [1, 1, 0, 1, 0])", "{'tp': 2, 'fp': 1, 'fn': 1, 'tn': 1, 'precision': 0.667, 'recall': 0.667}"),
                ("(['spam', 'ham', 'spam'], ['spam', 'spam', 'spam'], 'spam')", "{'tp': 2, 'fp': 1, 'fn': 0, 'tn': 0, 'precision': 0.667, 'recall': 1.0}"),
                ("([0, 0], [0, 0])", "{'tp': 0, 'fp': 0, 'fn': 0, 'tn': 2, 'precision': 0.0, 'recall': 0.0}"),
                ("([1, 1, 1], [0, 0, 1])", "{'tp': 1, 'fp': 0, 'fn': 2, 'tn': 0, 'precision': 1.0, 'recall': 0.333}"),
                ("([], [])", "{'tp': 0, 'fp': 0, 'fn': 0, 'tn': 0, 'precision': 0.0, 'recall': 0.0}"),
            ],
            [
                "Loop over `zip(y_true, y_pred)` and test `t == positive` and `p == positive` to choose which counter to increase.",
                "precision = tp / (tp + fp) and recall = tp / (tp + fn), each guarded against a zero denominator.",
            ],
            '''
            def confusion_counts(y_true, y_pred, positive=1):
                """Return tp, fp, fn, tn, precision and recall for the positive class."""
                tp = fp = fn = tn = 0
                for t, p in zip(y_true, y_pred):
                    if p == positive:
                        if t == positive:
                            tp += 1
                        else:
                            fp += 1          # flagged but not really positive
                    elif t == positive:
                        fn += 1              # a real positive we missed
                    else:
                        tn += 1
                precision = round(tp / (tp + fp), 3) if tp + fp else 0.0
                recall = round(tp / (tp + fn), 3) if tp + fn else 0.0
                return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "precision": precision, "recall": recall}
            ''',
        ),
        prob(
            "ml-knn-predict",
            "k-nearest neighbours from scratch",
            "hard",
            """
            Write `knn_predict(train_X, train_y, point, k)` that classifies `point` by majority vote among the `k` training points closest to it (Euclidean distance). If the vote ties, choose the label of the single closest point among the tied labels.

            **Example:** with `train_X = [[1, 1], [1, 2], [5, 5], [6, 5]]` and `train_y = ["A", "A", "B", "B"]`, `knn_predict(train_X, train_y, [2, 1], 3)` returns `"A"`.
            """,
            "knn_predict",
            '''
            def knn_predict(train_X, train_y, point, k):
                """Classify point by majority vote of its k nearest training points."""
                return train_y[0]
            ''',
            [
                ("([[1, 1], [1, 2], [5, 5], [6, 5]], ['A', 'A', 'B', 'B'], [2, 1], 3)", "'A'"),
                ("([[1, 1], [1, 2], [5, 5], [6, 5]], ['A', 'A', 'B', 'B'], [5, 6], 3)", "'B'"),
                ("([[0], [10]], ['low', 'high'], [9], 1)", "'high'"),
                ("([[0, 0], [4, 0], [0, 3]], ['x', 'y', 'z'], [0, 2], 2)", "'z'"),
                ("([[1], [2], [3], [10], [11]], [0, 0, 1, 1, 1], [2.4], 4)", "0"),
            ],
            [
                "Pair each training row with its distance: `sum((a - b) ** 2 for a, b in zip(row, point)) ** 0.5`, then sort by distance.",
                "Count labels among the first k; among the labels with the top count, return the one that appears earliest in the sorted list.",
            ],
            '''
            def knn_predict(train_X, train_y, point, k):
                """Classify point by majority vote of its k nearest training points."""
                def distance(row):
                    return sum((a - b) ** 2 for a, b in zip(row, point)) ** 0.5

                ranked = sorted(zip(train_X, train_y), key=lambda pair: distance(pair[0]))
                nearest = [label for _, label in ranked[:k]]
                counts = {}
                for label in nearest:
                    counts[label] = counts.get(label, 0) + 1
                best = max(counts.values())
                # tie-break: the closest point whose label has the top vote count
                return next(label for label in nearest if counts[label] == best)
            ''',
        ),
    ],
    [
        "Is your test score much lower than your training score? Ask me what that suggests.",
        "Not sure which metric to report? Tell me which mistake is more costly and I'll hint.",
        "Confused by a confusion matrix? Paste it and I'll help you read each cell.",
        "Want to compare models fairly? Ask me about train/test splits and cross-validation.",
    ],
)
