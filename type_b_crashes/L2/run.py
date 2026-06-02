# type_b_crashes/L2/run.py
from feature_processor import process_input

api_payload = {"features": "5.1,3.5,1.4,0.2", "label": "setosa"}
result = process_input(api_payload)
print(result)
