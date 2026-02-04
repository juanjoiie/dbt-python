import fireducks.pandas as pd
import os
from datetime import datetime

def validate_columns(df: pd.DataFrame, expected_columns: list) -> list:
    exist = []
    
    df_columns = df.columns.values.tolist()
    for col_name in range(len(df_columns)):
        flag = any(x == df_columns[col_name] for x in expected_columns)
        if not flag:
            exist.append(df_columns[col_name]) 
    return exist

def check_duplicates(df: pd.DataFrame, PKs: list) -> pd.DataFrame:
    df_copy = df.copy()
    
    df_dupes = df_copy[df_copy.duplicated(subset=PKs)]
    return df_dupes

def format_date_columns(df: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()
    
    dates = list(df.select_dtypes(include=['datetime64[ns]']))
    df_copy[dates] = df_copy[dates].apply(lambda x: x.dt.strftime("%Y-%m-%d_%H-%M-%S"))
    
    return df_copy
    
def fill_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()
    
    numbers = list(df.select_dtypes(include=['float64', 'int64']))
    df_copy[numbers] =  df[numbers].fillna(0)
    
    others = list(df.select_dtypes(exclude=['float64', 'int64']))
    df_copy[others] =  df[others].fillna('None')
    
    return df_copy

def trim_data(df: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()

    df_copy = df_copy.applymap(lambda x: x.strip() if isinstance(x, str) else x)
    return df_copy

def join_export_final_df(main_df: pd.DataFrame, location_df: pd.DataFrame, conf: object):    
    join_sources = pd.merge(main_df, location_df, left_on='orderid', right_on='locationid', how='left')
    
    now = datetime.now()
    execution_date = now.strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{conf['export']['filename']}_{execution_date}{conf['export']['ext']}"
    join_sources.to_csv(os.path.join(os.getcwd(),conf['export']['folder'],filename), index = False)
    print(f"The data has been saved into {filename}")
    
    join_sources.drop(["processed_date", "cleaned_date", "locationid"], axis = 1, inplace=True)
    dbt_filename = f"{conf['export']['filename']}{conf['export']['ext']}"
    join_sources.to_csv(os.path.join(conf['export']['dbt'],dbt_filename), index = False)
    print(f"The DBT backup file has been saved into the seeds folder as {dbt_filename}")