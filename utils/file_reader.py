import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def read_csv_summary(filename: str) -> str:
    df = pd.read_csv(DATA_DIR / filename)
    return f"CSV file '{filename}' has {len(df)} rows and {len(df.columns)} columns."

def read_parquet_summary(filename: str) -> str:
    df = pd.read_parquet(DATA_DIR / filename)
    return f"Parquet file '{filename}' has {len(df)} rows and {len(df.columns)} columns."
