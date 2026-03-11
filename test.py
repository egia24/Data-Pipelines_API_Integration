import requests
import pandas as pd
API_URL = "https://fakestoreapi.com/products"

response = requests.get(API_URL)
data = response.json()

print(pd.DataFrame(data))