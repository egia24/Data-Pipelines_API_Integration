from get_data import get_data
from clean_data import clean_data
from db_config import get_connect
from load_to_db import load_to_db
API_URL = "https://fakestoreapi.com/products"

def data_pipeline_api():
    raw_data = get_data(API_URL)
    cleaned_data = clean_data(raw_data)
    conn = get_connect()
    load_to_db(cleaned_data, conn)

if __name__ == "__main__":
    data_pipeline_api()