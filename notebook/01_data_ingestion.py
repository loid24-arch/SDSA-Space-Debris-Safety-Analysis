from email.header import Header
import pandas as pd
import pathlib
from pathlib import Path
import pyarrow
from pandas import read_parquet, to_datetime

all_csv_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/raw/')
new_path = Path('/Users/nitisharathod/PycharmProjects/SDSA/data/ingested/')
ingested_csv = [1]
for f in all_csv_path.rglob('*.csv'):
    if f.stem not in ingested_csv:
            df = pd.read_csv(f)
            if 'EPOCH' in df.columns:
                if not pd.api.types.is_datetime64_any_dtype(df['EPOCH']):
                    df['EPOCH'] = pd.to_datetime(df['EPOCH'])
            df.to_parquet(new_path /f'{f.stem}.parquet', engine='pyarrow', index=False)
            ingested_csv.append(f.stem)