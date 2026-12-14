"""
PyLearn - Unit V: Python Libraries
Topic 25: Data modelling and ML - Scikit-learn, XGBoost, ELI5
How to run: python 25_ml_modelling.py
"""
from _optional import try_import

# Example 0: accuracy by hand (always runs)
print("--- Example 0: accuracy in plain Python ---")
y_true = [1, 0, 1, 1, 0, 1]
y_pred = [1, 0, 0, 1, 0, 1]
print("accuracy:", round(sum(t == p for t, p in zip(y_true, y_pred)) / len(y_true), 3))

sk = try_import("sklearn", "scikit-learn")
if sk:
    from sklearn.datasets import load_iris
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, confusion_matrix
    X, y = load_iris(return_X_y=True)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42)

    print("--- Example 1: Decision tree ---")
    tree = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_tr, y_tr)
    print("accuracy:", round(accuracy_score(y_te, tree.predict(X_te)), 3))

    print("--- Example 2: Logistic regression + confusion matrix ---")
    lr = LogisticRegression(max_iter=500).fit(X_tr, y_tr)
    print(confusion_matrix(y_te, lr.predict(X_te)))

    xgb = try_import("xgboost")
    if xgb:
        print("--- Example 3: XGBoost ---")
        model = xgb.XGBClassifier(n_estimators=50, max_depth=3, verbosity=0).fit(X_tr, y_tr)
        print("accuracy:", round(accuracy_score(y_te, model.predict(X_te)), 3))

    print("--- Example 4: Feature importance (what ELI5 explains) ---")
    names = load_iris().feature_names
    for n, imp in sorted(zip(names, tree.feature_importances_), key=lambda t: -t[1]):
        print(f"{n:20} {imp:.3f}")
    try_import("eli5")  # eli5.show_weights(tree, feature_names=names) in Jupyter
