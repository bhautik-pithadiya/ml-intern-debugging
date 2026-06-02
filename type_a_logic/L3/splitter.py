# type_a_logic/L3/splitter.py
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression


def create_imbalanced_dataset(n_samples: int = 500, random_state: int = 42):
    """Create synthetic imbalanced dataset: 90% class 0, 10% class 1."""
    rng = np.random.RandomState(random_state)
    n_minority = int(n_samples * 0.1)
    n_majority = n_samples - n_minority
    X_maj = rng.randn(n_majority, 4)
    X_min = rng.randn(n_minority, 4) + 2.0
    X = np.vstack([X_maj, X_min])
    y = np.array([0] * n_majority + [1] * n_minority)
    return X, y


def split_and_train(X, y, test_size=0.2, random_state=42):
    """
    Split data and train LogisticRegression.
    BUG: missing stratify=y — class imbalance not preserved in test set.
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state,
    )
    model = LogisticRegression(max_iter=200, random_state=random_state)
    model.fit(X_train, y_train)
    accuracy = model.score(X_test, y_test)
    test_class_dist = pd.Series(y_test).value_counts(normalize=True).to_dict()
    return {
        "accuracy": accuracy,
        "test_class_distribution": test_class_dist,
        "n_test_minority": int(sum(y_test == 1)),
    }
