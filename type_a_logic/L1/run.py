# type_a_logic/L1/run.py
from metrics import calculate_accuracy

y_true = [0, 1, 1, 0, 1, 0, 1, 0, 1, 1]
y_pred = [0, 1, 1, 0, 1, 0, 1, 0, 1, 1]  # perfect predictions

acc = calculate_accuracy(y_true, y_pred)
print(f"Accuracy on perfect predictions: {acc}")
print(f"Expected: 1.0, Got: {acc}")
if acc != 1.0:
    print("BUG DETECTED: accuracy is not 1.0 even for perfect predictions")
    print("Open type_a_logic/L1/metrics.py line 8 — find the off-by-one error")
