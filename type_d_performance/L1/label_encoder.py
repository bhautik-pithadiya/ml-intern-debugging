# type_d_performance/L1/label_encoder.py
import time


def encode_labels_slow(labels: list[str]) -> list[int]:
    """
    BUG LINE 9: list.index() is O(n), called n times -> O(n²) total.
    Fix: build dict {label: id} once, use O(1) lookup.
    """
    unique_labels = sorted(set(labels))
    encoded = []
    label_to_id = {label: idx for idx, label in enumerate(unique_labels)}
    encoded = [label_to_id[label] for label in labels]
    return encoded


def encode_labels_fast(labels: list[str]) -> list[int]:
    """Reference O(n) implementation."""
    unique_labels = sorted(set(labels))
    label_to_id = {label: idx for idx, label in enumerate(unique_labels)}
    return [label_to_id[label] for label in labels]


def benchmark(n: int = 5000) -> dict:
    import random, string
    vocab = [random.choice(string.ascii_letters) * 3 for _ in range(20)]
    labels = [random.choice(vocab) for _ in range(n)]
    t0 = time.perf_counter()
    encode_labels_slow(labels)
    slow_time = time.perf_counter() - t0
    t0 = time.perf_counter()
    encode_labels_fast(labels)
    fast_time = time.perf_counter() - t0
    return {"slow_seconds": slow_time, "fast_seconds": fast_time, "speedup": slow_time / (fast_time + 1e-9)}
