import os
import fireducks.pandas as pd

from db_connection import db_credentials, db_query
from parquet_data import write_pq
from utilities import yaml_configuration

conf_yaml = 'summary.yaml'
conf_path = os.path.join(os.getcwd(), conf_yaml)
db_engine = os.path.splitext(os.path.basename(__file__))[0].split("_")[1]

if __name__ == '__main__':
    conf = yaml_configuration(conf_path)
    db_conn = db_credentials(conf, db_engine)
    sql_query = open(os.path.join(os.getcwd(),conf['summary']['sql']), 'r')

    results, names = db_query(db_conn, sql_query)
    customers = pd.DataFrame(results, columns=names)
    
    extract_name = write_pq(customers, conf['summary']['date_filter'], conf['summary']['pq_name'], conf['summary']['pq_extention'])  
    print(f"The data has been saved into {extract_name}")