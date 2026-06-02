# type_d_performance/L2/trainer.py
import time
from pathlib import Path
import pandas as pd
import numpy as np

DATA_PATH = Path(__file__).parent / "data" / "features.csv"


def train_epochs_slow(n_epochs: int = 50) -> float:
    """
    BUG LINE 12: pd.read_csv() inside loop -> reads file n_epochs times.
    """
    total_loss = 0.0
    df = pd.read_csv(DATA_PATH)
    for epoch in range(n_epochs):
        X = df.drop(columns=["label"]).values
        y = df["label"].values
        loss = float(np.mean((X.mean(axis=1) - y) ** 2))
        total_loss += loss
    return total_loss / n_epochs


def train_epochs_fast(n_epochs: int = 50) -> float:
    """Reference: load data once, loop over epochs."""
    df = pd.read_csv(DATA_PATH)
    X = df.drop(columns=["label"]).values
    y = df["label"].values
    total_loss = 0.0
    for epoch in range(n_epochs):
        loss = float(np.mean((X.mean(axis=1) - y) ** 2))
        total_loss += loss
    return total_loss / n_epochs


def benchmark(n_epochs: int = 50) -> dict:
    t0 = time.perf_counter()
    loss_slow = train_epochs_slow(n_epochs)
    slow_time = time.perf_counter() - t0
    t0 = time.perf_counter()
    loss_fast = train_epochs_fast(n_epochs)
    fast_time = time.perf_counter() - t0
    return {"slow_seconds": slow_time, "fast_seconds": fast_time,
            "speedup": slow_time / (fast_time + 1e-9), "loss_slow": loss_slow, "loss_fast": loss_fast}
