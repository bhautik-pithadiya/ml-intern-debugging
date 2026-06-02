# type_c_env/L2/run.py
from data_reader import read_sample_data
df = read_sample_data()
print(df)
print(f"\nShape: {df.shape}")
