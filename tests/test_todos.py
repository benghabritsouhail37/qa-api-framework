# tests/test_todos.py
# Tests sur l'endpoint /todos

from config.config import ENDPOINTS
from utils.validators import assert_status_code, assert_json_keys

REQUIRED_KEYS = ["id", "userId", "title", "completed"]


class TestGetTodos:
    """Tests sur les tâches (todos)"""

    def test_get_all_todos_status_200(self, api):
        """Vérifie que la liste des todos retourne 200."""
        response = api.get(ENDPOINTS["todos"])
        assert_status_code(response, 200)

    def test_get_todo_structure(self, api):
        """Vérifie la structure d'un todo."""
        response = api.get(f"{ENDPOINTS['todos']}/1")
        data = response.json()
        assert_json_keys(data, REQUIRED_KEYS)

    def test_todo_completed_is_boolean(self, api):
        """Vérifie que le champ 'completed' est bien un booléen."""
        response = api.get(f"{ENDPOINTS['todos']}/1")
        data = response.json()
        assert isinstance(data["completed"], bool), (
            f"'completed' devrait être un booléen, reçu : {type(data['completed'])}"
        )

    def test_filter_completed_todos(self, api):
        """Vérifie qu'on peut filtrer les todos complétés."""
        response = api.get(ENDPOINTS["todos"], params={"completed": "true"})
        assert_status_code(response, 200)
        data = response.json()
        assert all(todo["completed"] is True for todo in data), (
            "Tous les todos filtrés devraient être complétés"
        )

    def test_filter_incomplete_todos(self, api):
        """Vérifie qu'on peut filtrer les todos non complétés."""
        response = api.get(ENDPOINTS["todos"], params={"completed": "false"})
        assert_status_code(response, 200)
        data = response.json()
        assert all(todo["completed"] is False for todo in data), (
            "Tous les todos filtrés devraient être non complétés"
        )
