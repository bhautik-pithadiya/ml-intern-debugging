# type_b_crashes/L2/feature_processor.py
import numpy as np


def compute_mean(features: list[float]) -> float:
    return float(np.mean(features))


def process_input(raw_input) -> dict:
    """
    BUG LINE 12: raw_input["features"] is string "5.1,3.5,1.4,0.2" not a list.
    compute_mean() receives a string -> TypeError.
    """
    mean_val = compute_mean([float(x) for x in raw_input["features"].split(",")])
    return {"mean_feature": mean_val, "raw": raw_input["features"]}
