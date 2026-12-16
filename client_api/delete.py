import requests
from api_client import auth_headers

id = input('Entre the if of product that you want to delete : ')
endpoint = f"http://127.0.0.1:8000/product/{id}/delete/"
response = requests.delete(endpoint, headers=auth_headers())
print(response.status_code)
