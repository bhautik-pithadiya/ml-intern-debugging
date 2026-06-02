# type_b_crashes/L1/config_reader.py

def load_model_config(config: dict) -> str:
    """
    Extract model type from config dict.
    BUG LINE 9: accesses 'model_name' which doesn't exist -> KeyError.
    """
    model_type = config["model_type"]
    n_estimators = config.get("n_estimators", 100)
    return f"{model_type}(n_estimators={n_estimators})"
