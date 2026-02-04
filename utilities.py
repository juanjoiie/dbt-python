import fireducks.pandas as pd
import json
import os
import requests
import yaml

from flask import jsonify

def yaml_configuration(filepath: str) -> bool:
    assert os.path.exists(filepath) == True, f"The YAML file '{filepath}' does not exist"
    with open(os.path.join(os.getcwd(), filepath), 'r') as file:
        configuration = yaml.safe_load(file)
    return configuration

def oldest_sourcefile(extract_folder: str, file_ext: str) -> str:
    source_path = os.path.join(os.getcwd(), extract_folder)
    files = [f for f in os.listdir(source_path) if f.lower().endswith(file_ext)]
    file = [os.path.join(source_path, basename) for basename in files]
    return min(file, key=os.path.getctime)

def newest_sourcefile(extract_folder: str, file_ext: str) -> str:
    source_path = os.path.join(os.getcwd(), extract_folder)
    files = [f for f in os.listdir(source_path) if f.lower().endswith(file_ext)]
    file = [os.path.join(source_path, basename) for basename in files]
    return max(file, key=os.path.getctime)

def get_json_data(json_path: str) -> pd.DataFrame:
    try:
        with open(json_path, 'r') as file:
            data = json.load(file)
        df_json = pd.DataFrame(data)
        return df_json
    except (Exception) as error:
        print(f"JSON file: '{json_path}' cannot be opened")
        
def get_api_data(conf: object) -> json:
    if conf['source']['API_download'] is False:
        with open(os.path.join(os.getcwd(), conf['source']['folder'], conf['source']['json_api']), 'r') as file:
            country_data = json.load(file)  
    else:
        try:
            response = requests.get(conf['source']['API'])
            # Raises an HTTPError if the HTTP request returned an unsuccessful status code
            response.raise_for_status()  
            country_data = response.json()
            with open(os.path.join(os.getcwd(), conf['source']['folder'], conf['source']['json_api']), 'w') as file:
                json.dump(country_data, file)
                
        except requests.exceptions.HTTPError as http_err:
            return jsonify({'error': f'HTTP error occurred: {http_err}'}), 500
        except Exception as err:
            return jsonify({'error': f'Other error occurred: {err}'}), 500
    return country_data