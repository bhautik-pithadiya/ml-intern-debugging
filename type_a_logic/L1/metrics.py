# type_a_logic/L1/metrics.py

def calculate_accuracy(y_true: list, y_pred: list) -> float:
    """
    Calculate prediction accuracy.
    BUG LINE 8: adds 1 to correct count — always inflates accuracy by 1/n.
    """
    correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
    return (correct) / len(y_true)


def calculate_error_rate(y_true: list, y_pred: list) -> float:
    return 1.0 - calculate_accuracy(y_true, y_pred)
