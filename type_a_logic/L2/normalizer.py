# type_a_logic/L2/normalizer.py
import numpy as np


def mean_normalize(X: np.ndarray) -> np.ndarray:
    """
    Apply mean normalization: (X - mean) / std per feature (column).
    BUG LINE 11: axis=1 computes stats per row instead of per column.
    """
    # BUG LINE 11: axis=1 should be axis=0
    mean = np.mean(X, axis=0, keepdims=True)
    std = np.std(X, axis=0, keepdims=True) + 1e-8
    return (X - mean) / std


def mean_normalize_correct(X: np.ndarray) -> np.ndarray:
    """Reference implementation for tests."""
    mean = np.mean(X, axis=0)
    std = np.std(X, axis=0) + 1e-8
    return (X - mean) / std
