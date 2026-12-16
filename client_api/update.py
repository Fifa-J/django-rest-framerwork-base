import requests
from api_client import auth_headers

product_id = input("ID du produit à modifier : ")
endpoint = f"http://127.0.0.1:8000/product/{product_id}/update/"
response = requests.put(
    endpoint,
    json={'name': 'Ananas', 'content': 'Fruit tropical', 'price': 4.5},
    headers=auth_headers(),
)
print(response.json())
print(response.status_code)

