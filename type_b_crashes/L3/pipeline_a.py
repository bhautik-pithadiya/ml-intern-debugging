# type_b_crashes/L3/pipeline_a.py

def load_samples(n: int = 5) -> list[dict]:
    """
    BUG LINE 6: wraps list in dict instead of returning list directly.
    """
    samples = [{"feature": float(i), "label": i % 2} for i in range(n)]
    return samples
