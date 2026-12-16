from getpass import getpass

import requests


AUTH_URL = 'http://127.0.0.1:8000/api/auth'


def auth_headers() -> dict[str, str]:
    username = input('Nom utilisateur : ')
    password = getpass('Mot de passe : ')
    response = requests.post(
        AUTH_URL,
        data={'username': username, 'password': password},
        timeout=10,
    )
    response.raise_for_status()
    token = response.json().get('token')
    if not token:
        raise RuntimeError('La réponse de /api/auth ne contient pas de jeton.')
    return {'Authorization': f'Token {token}'}
