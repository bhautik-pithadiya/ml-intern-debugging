# type_c_env/L1/run.py
from model_loader import load_model_metadata
result = load_model_metadata()
print(f"Model path: {result['path']}")
print(f"File exists: {result['exists']}")
