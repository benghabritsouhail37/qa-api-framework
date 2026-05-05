# tests/test_posts.py
# Tests CRUD complets sur l'endpoint /posts

import pytest
from config.config import ENDPOINTS
from utils.validators import (
    assert_status_code,
    assert_response_time,
    assert_json_keys,
    assert_not_empty,
)

REQUIRED_KEYS = ["id", "title", "body", "userId"]


class TestGetPosts:
    """Tests de lecture (GET)"""

    def test_get_all_posts_status_200(self, api):
        """Vérifie que la liste des posts retourne un statut 200."""
        response = api.get(ENDPOINTS["posts"])
        assert_status_code(response, 200)

    def test_get_all_posts_returns_list(self, api):
        """Vérifie que la réponse est bien une liste non vide."""
        response = api.get(ENDPOINTS["posts"])
        data = response.json()
        assert isinstance(data, list), "La réponse devrait être une liste"
        assert len(data) > 0, "La liste ne devrait pas être vide"

    def test_get_all_posts_response_time(self, api):
        """Vérifie que le temps de réponse est inférieur à 2 secondes."""
        response = api.get(ENDPOINTS["posts"])
        assert_response_time(response, max_ms=2000)

    def test_get_single_post_status_200(self, api):
        """Vérifie qu'on peut récupérer un post par son ID."""
        response = api.get(f"{ENDPOINTS['posts']}/1")
        assert_status_code(response, 200)

    def test_get_single_post_structure(self, api):
        """Vérifie que le post retourné contient les champs obligatoires."""
        response = api.get(f"{ENDPOINTS['posts']}/1")
        data = response.json()
        assert_json_keys(data, REQUIRED_KEYS)

    def test_get_single_post_fields_not_empty(self, api):
        """Vérifie que les champs du post ne sont pas vides."""
        response = api.get(f"{ENDPOINTS['posts']}/1")
        data = response.json()
        assert_not_empty(data["title"], "title")
        assert_not_empty(data["body"], "body")

    def test_get_nonexistent_post_returns_404(self, api):
        """Vérifie qu'un post inexistant retourne 404."""
        response = api.get(f"{ENDPOINTS['posts']}/99999")
        assert_status_code(response, 404)

    def test_filter_posts_by_user(self, api, sample_user_id):
        """Vérifie qu'on peut filtrer les posts par userId."""
        response = api.get(ENDPOINTS["posts"], params={"userId": sample_user_id})
        assert_status_code(response, 200)
        data = response.json()
        assert all(
            post["userId"] == sample_user_id for post in data
        ), "Tous les posts devraient appartenir au même utilisateur"


class TestCreatePost:
    """Tests de création (POST)"""

    def test_create_post_status_201(self, api, sample_post):
        """Vérifie que la création d'un post retourne 201."""
        response = api.post(ENDPOINTS["posts"], payload=sample_post)
        assert_status_code(response, 201)

    def test_create_post_returns_id(self, api, sample_post):
        """Vérifie que le post créé a bien un ID attribué."""
        response = api.post(ENDPOINTS["posts"], payload=sample_post)
        data = response.json()
        assert "id" in data, "Le post créé devrait avoir un ID"
        assert isinstance(data["id"], int), "L'ID devrait être un entier"

    def test_create_post_data_persisted(self, api, sample_post):
        """Vérifie que les données envoyées sont bien dans la réponse."""
        response = api.post(ENDPOINTS["posts"], payload=sample_post)
        data = response.json()
        assert data["title"] == sample_post["title"]
        assert data["body"] == sample_post["body"]
        assert data["userId"] == sample_post["userId"]

    def test_create_post_without_title(self, api):
        """Vérifie le comportement avec un titre manquant."""
        payload = {"body": "Contenu sans titre", "userId": 1}
        response = api.post(ENDPOINTS["posts"], payload=payload)
        # L'API accepte (201) mais le titre sera absent — à adapter selon les règles métier
        assert response.status_code in [201, 400]


class TestUpdatePost:
    """Tests de mise à jour (PUT)"""

    def test_update_post_status_200(self, api):
        """Vérifie que la mise à jour retourne 200."""
        payload = {"id": 1, "title": "Titre mis à jour", "body": "Nouveau contenu", "userId": 1}
        response = api.put(f"{ENDPOINTS['posts']}/1", payload=payload)
        assert_status_code(response, 200)

    def test_update_post_data_changed(self, api):
        """Vérifie que les données sont bien mises à jour dans la réponse."""
        new_title = "Titre modifié par QA"
        payload = {"id": 1, "title": new_title, "body": "Contenu modifié", "userId": 1}
        response = api.put(f"{ENDPOINTS['posts']}/1", payload=payload)
        data = response.json()
        assert data["title"] == new_title


class TestDeletePost:
    """Tests de suppression (DELETE)"""

    def test_delete_post_status_200(self, api):
        """Vérifie que la suppression retourne 200."""
        response = api.delete(f"{ENDPOINTS['posts']}/1")
        assert_status_code(response, 200)

    def test_delete_post_returns_empty(self, api):
        """Vérifie que la réponse après suppression est vide."""
        response = api.delete(f"{ENDPOINTS['posts']}/1")
        data = response.json()
        assert data == {}, "La réponse de suppression devrait être vide"
