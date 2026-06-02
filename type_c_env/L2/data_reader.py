# type_c_env/L2/data_reader.py
from pathlib import Path

import pandas as pd

def read_sample_data() -> pd.DataFrame:
    """
    BUG LINE 8: "data/sample.csv" is relative to CWD, not to this file's location.
    """
    df = Path(__file__).parent / "data" / "sample.csv"
    return pd.read_csv(df)
