# utils/api_client.py
# Client HTTP réutilisable pour tous les tests

import requests
from config.config import BASE_URL, TIMEOUT


class APIClient:
    """
    Client HTTP centralisé.
    Toutes les requêtes passent ici pour éviter la duplication de code.
    """

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

    def get(self, endpoint: str, params: dict = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.get(url, params=params, timeout=TIMEOUT)

    def post(self, endpoint: str, payload: dict = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.post(url, json=payload, timeout=TIMEOUT)

    def put(self, endpoint: str, payload: dict = None) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.put(url, json=payload, timeout=TIMEOUT)

    def delete(self, endpoint: str) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return self.session.delete(url, timeout=TIMEOUT)
