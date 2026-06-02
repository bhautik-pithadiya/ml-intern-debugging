# type_c_env/L1/model_loader.py
import os
from pathlib import Path
from dotenv import load_dotenv

def get_model_path() -> Path:
    """
    BUG: os.environ["MODEL_PATH"] raises KeyError if env var not set.
    """
    load_dotenv() 
    model_path = os.environ.get("MODEL_PATH")
    return Path(model_path)


def load_model_metadata() -> dict:
    path = get_model_path()
    return {"path": str(path), "exists": path.exists()}
