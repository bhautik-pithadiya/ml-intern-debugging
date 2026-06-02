# type_c_env/L3/run.py
 # succeeds — lightgbm import is lazy
from inference import run_inference


print("Module imported successfully")
print("Now calling inference function...")
result = run_inference([5.1, 3.5, 1.4, 0.2])  # fails here
print(result)
