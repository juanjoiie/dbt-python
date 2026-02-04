import fireducks.pandas as pd
import os

from parquet_data import read_pq, write_pq
from utilities import yaml_configuration, newest_sourcefile
from clean_df import validate_columns, check_duplicates, format_date_columns, fill_missing_values, trim_data

conf_yaml = 'summary.yaml'
conf_path = os.path.join(os.getcwd(), conf_yaml)

if __name__ == '__main__':
    conf = yaml_configuration(conf_path)
    source_path = newest_sourcefile(conf['summary']['pq_name'], conf['summary']['pq_extention'])
    load_df = read_pq(source_path)

    columns = validate_columns(load_df, conf['summary']['columns'])
    if not columns:
        #proc_date = load_df[conf['summary']['date_filter']].iat[0]
        load_df = load_df.drop_duplicates()
        duplicates = check_duplicates(load_df,conf['summary']['pk'])
        if duplicates.empty:
           clean_df = (load_df.pipe(format_date_columns).pipe(fill_missing_values).pipe(trim_data))
           cleaned_extract = write_pq(clean_df, conf['summary']['date_clean_filter'], conf['summary']['pq_clean'], conf['summary']['pq_extention'])  
           print(f"The data has been saved into {cleaned_extract}")
        else:
            print(f"Duplicated values:\n{duplicates}")
    else:
        print(f"Check the column(s) {columns}")