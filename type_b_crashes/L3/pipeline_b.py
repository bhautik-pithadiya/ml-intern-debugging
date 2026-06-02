# type_b_crashes/L3/pipeline_b.py
from pipeline_a import load_samples


def enrich_samples(samples: list[dict]) -> list[dict]:
    enriched = []
    for s in samples:  # AttributeError if samples is dict, not list
        enriched.append({**s, "feature_squared": s["feature"] ** 2})
    return enriched


def run_stage_b():
    raw = load_samples()
    return enrich_samples(raw)
