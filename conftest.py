# conftest.py
# Fixtures partagées entre tous les tests (pattern Pytest)

import pytest
from utils.api_client import APIClient


@pytest.fixture(scope="session")
def api():
    """
    Fixture principale : crée un seul client HTTP pour toute la session de tests.
    Scope 'session' = instancié une seule fois, partagé entre tous les tests.
    """
    return APIClient()


@pytest.fixture
def sample_post():
    """Données d'exemple pour créer un post."""
    return {
        "title": "Test Automatisé QA",
        "body": "Ce post est créé par le framework de test.",
        "userId": 1,
    }


@pytest.fixture
def sample_user_id():
    """ID utilisateur de référence pour les tests."""
    return 1
