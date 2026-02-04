import fireducks.pandas as pd
import os

from parquet_data import read_pq
from utilities import yaml_configuration, newest_sourcefile, get_json_data, get_api_data
from clean_df import check_duplicates
from geo_data import get_country_lat_long, clean_api_data, coalesce_city
from clean_df import join_export_final_df

conf_yaml = 'summary.yaml'
conf_path = os.path.join(os.getcwd(), conf_yaml)

if __name__ == '__main__':
    conf = yaml_configuration(conf_path)
    df_json = get_json_data(os.path.join(os.getcwd(), conf['source']['folder'], conf['source']['json_geo']))
    df_json = df_json.drop_duplicates()
    duplicates = check_duplicates(df_json,conf['source']['pk'])
    if duplicates.empty:
        df_city = get_country_lat_long(df_json)
        api_city = get_api_data(conf)
        df_api = clean_api_data(api_city)
        df_location = coalesce_city(df_city, df_api)
        
        source_path = newest_sourcefile(conf['summary']['pq_clean'], conf['summary']['pq_extention'])
        clean_df = read_pq(source_path)
        join_export_final_df(clean_df, df_location, conf)
    else:
        print(f"Duplicated values:\n{duplicates}")