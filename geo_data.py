import fireducks.pandas as pd
import reverse_geocode
import numpy as np

def get_country_lat_long(df: pd.DataFrame):
    df_copy = df.copy()
    lat = df_copy['latitude'].to_list()
    lon = df_copy['longitude'].to_list()
    
    coords = list(zip(lat, lon))
    geo_info = reverse_geocode.search(coords)
    df_geo = pd.DataFrame(geo_info)
    
    df_country = df_geo[["latitude", "longitude", "country"]]
    df_final = pd.merge(df_copy, df_country, on=['latitude', 'longitude'], how='left')
    return df_final

def clean_api_data(api_data: list) -> pd.DataFrame:
    content = api_data['data']
    df = pd.json_normalize(content)
    df_index = df[['country', 'cities']]
    df_index['city'] = df_index['cities'].apply(lambda x: ', '.join([str(i) for i in x]))
    df_index.drop('cities', axis=1, inplace=True)
    return df_index
    
def coalesce_city(df: pd.DataFrame, df_api: pd.DataFrame) -> pd.DataFrame:
    df_copy = df.copy()

    def search_city(city_source: str) -> list:
        df_country = df_api[df_api['city'].str.contains(city_source)]
        return list(df_country["country"])
    
    df_copy['country_api'] = df_copy['city'].apply(lambda x: search_city(x))
    df_copy['country_api'] = df_copy['country_api'].apply(lambda x: ', '.join([str(i) for i in x]))
    
    df_copy['countries'] = np.where(df_copy['country'] is None, df_copy['country'], df_copy['country_api'])
    df_copy.drop(["country", "country_api"], axis = 1, inplace=True)
    return df_copy