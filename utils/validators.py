# utils/validators.py
# Fonctions utilitaires pour valider les réponses API


def assert_status_code(response, expected_code: int):
    """Vérifie que le code HTTP est celui attendu."""
    assert response.status_code == expected_code, (
        f"Statut attendu : {expected_code} | Reçu : {response.status_code}\n"
        f"Réponse : {response.text}"
    )


def assert_response_time(response, max_ms: int = 2000):
    """Vérifie que le temps de réponse est acceptable."""
    elapsed_ms = response.elapsed.total_seconds() * 1000
    assert elapsed_ms < max_ms, (
        f"Réponse trop lente : {elapsed_ms:.0f}ms (max autorisé : {max_ms}ms)"
    )


def assert_json_keys(data: dict, required_keys: list):
    """Vérifie que le JSON contient les champs obligatoires."""
    for key in required_keys:
        assert key in data, f"Champ manquant dans la réponse : '{key}'"


def assert_not_empty(value, field_name: str):
    """Vérifie qu'un champ n'est pas vide."""
    assert value not in (None, "", [], {}), (
        f"Le champ '{field_name}' ne doit pas être vide"
    )
