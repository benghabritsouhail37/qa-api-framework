# tests/test_users.py
# Tests sur l'endpoint /users

from config.config import ENDPOINTS
from utils.validators import assert_status_code, assert_json_keys, assert_not_empty

REQUIRED_KEYS = ["id", "name", "username", "email", "address", "phone", "website", "company"]


class TestGetUsers:
    """Tests de lecture sur les utilisateurs"""

    def test_get_all_users_status_200(self, api):
        """Vérifie que la liste des utilisateurs retourne 200."""
        response = api.get(ENDPOINTS["users"])
        assert_status_code(response, 200)

    def test_get_all_users_count(self, api):
        """Vérifie que la liste contient 10 utilisateurs (données de démo)."""
        response = api.get(ENDPOINTS["users"])
        data = response.json()
        assert len(data) == 10, f"Attendu 10 utilisateurs, reçu : {len(data)}"

    def test_get_user_by_id_structure(self, api):
        """Vérifie que l'objet utilisateur contient tous les champs attendus."""
        response = api.get(f"{ENDPOINTS['users']}/1")
        data = response.json()
        assert_json_keys(data, REQUIRED_KEYS)

    def test_get_user_email_format(self, api):
        """Vérifie que l'email de l'utilisateur contient un @."""
        response = api.get(f"{ENDPOINTS['users']}/1")
        data = response.json()
        assert "@" in data["email"], f"Email invalide : {data['email']}"

    def test_get_user_address_has_city(self, api):
        """Vérifie que l'adresse de l'utilisateur contient une ville."""
        response = api.get(f"{ENDPOINTS['users']}/1")
        data = response.json()
        assert_not_empty(data["address"].get("city"), "address.city")

    def test_get_nonexistent_user_returns_404(self, api):
        """Vérifie qu'un utilisateur inexistant retourne 404."""
        response = api.get(f"{ENDPOINTS['users']}/99999")
        assert_status_code(response, 404)
