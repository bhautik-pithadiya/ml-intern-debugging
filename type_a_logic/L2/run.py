# type_a_logic/L2/run.py
import numpy as np
from normalizer import mean_normalize

X = np.array([
    [1.0, 200.0, 0.5],
    [2.0, 400.0, 1.0],
    [3.0, 600.0, 1.5],
    [4.0, 800.0, 2.0],
])

result = mean_normalize(X)
print("Normalized matrix:")
print(result)
print("\nColumn means after normalization (should be ~0.0 for correct impl):")
print(result.mean(axis=0))
print("\nIf column means are NOT ~0, the bug is in which axis is used.")
