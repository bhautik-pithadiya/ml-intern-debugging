# type_c_env/L3/inference.py

def run_inference(features: list[float]) -> dict:
    """
    BUG: lightgbm imported inside function — not in requirements.txt.
    Import error appears at runtime (when called), NOT at startup.
    Fix: add lightgbm>=3.3.0 to requirements.txt then pip install.
    """
    import lightgbm as lgb 
    return {"prediction": 0, "confidence": 0.9}
