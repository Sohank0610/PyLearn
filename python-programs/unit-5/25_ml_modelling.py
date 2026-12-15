"""
PyLearn - Unit V: Python Libraries
Topic 25: Data modelling and machine learning
Sub-points: Scikit-learn, XGBoost, ELI5
How to run: python 25_ml_modelling.py   (examples whose libraries are missing print SKIP; set PYLEARN_FAST=1 to skip the slow ones)
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/5/ml-modelling).
Install the libraries with: pip install -r ../requirements-unit5.txt
"""
import importlib.util
import os

PIP_NAMES = {'eli5': 'eli5', 'numpy': 'numpy', 'sklearn': 'scikit-learn', 'xgboost': 'xgboost'}
SLOW = set(['eli5', 'xgboost'])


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


# Example 1: Linear regression: predicting flat prices
print("--- Example 1: Linear regression: predicting flat prices ---")
if have('numpy', 'sklearn'):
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

# Example 2: Classifying iris flowers: three models compared
print("--- Example 2: Classifying iris flowers: three models compared ---")
if have('sklearn'):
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

# Example 3: Accuracy and the confusion matrix
print("--- Example 3: Accuracy and the confusion matrix ---")
if have('sklearn'):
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

# Example 4: XGBoost and ELI5 permutation importance
print("--- Example 4: XGBoost and ELI5 permutation importance ---")
if have('eli5', 'sklearn', 'xgboost'):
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
