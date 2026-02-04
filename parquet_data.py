
import fireducks.pandas as pd
import os
from datetime import datetime

def read_pq(filepath: str) -> pd.DataFrame:
    try:
        df = pd.read_parquet(filepath)
        return df
    except:    
        print(f"The file '{filepath}' can not be loaded")

def write_pq(df: pd.DataFrame, exec_date: datetime, folder: str, ext: str) -> str:
    now = datetime.now()
    execution_date = now.strftime("%Y-%m-%d_%H-%M-%S_%f")[:-3]
    df[exec_date]= execution_date
    filename = f"{folder}_{execution_date}{ext}"
    try:
        df.to_parquet(os.path.join(os.getcwd(),folder,filename), engine='pyarrow', compression='snappy')
        return filename
    except:
        print(f"The filename '{filename}' cannot be modified")