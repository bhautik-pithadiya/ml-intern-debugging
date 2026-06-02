# type_b_crashes/L3/pipeline_c.py
from pipeline_b import run_stage_b


def summarize(samples: list[dict]) -> dict:
    n = len(samples)
    return {
        "mean_feature": sum(s["feature"] for s in samples) / n,
        "mean_feature_squared": sum(s["feature_squared"] for s in samples) / n,
    }


def run_pipeline():
    enriched = run_stage_b()
    return summarize(enriched)
