import requests
from api_client import auth_headers

endpoint = "http://127.0.0.1:8000/product/create/"
response = requests.post(
    endpoint,
    json={'name': 'Ananas', 'content': 'Fruit sucre', 'price': 2.5},
    headers=auth_headers(),
)
print(response.json())
print(response.status_code)