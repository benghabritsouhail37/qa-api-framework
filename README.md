# 🧪 QA API Test Framework

Framework de tests automatisés pour API REST, développé avec **Python** et **Pytest**.

> Projet réalisé dans le cadre d'une démarche QA professionnelle — démonstration de compétences en automatisation de tests.

---

## 🏗️ Architecture du projet

```
qa-api-framework/
├── config/
│   └── config.py          # Configuration centrale (URL, endpoints, timeout)
├── utils/
│   ├── api_client.py      # Client HTTP réutilisable (GET, POST, PUT, DELETE)
│   └── validators.py      # Fonctions d'assertion personnalisées
├── tests/
│   ├── test_posts.py      # Tests CRUD sur /posts (14 cas de test)
│   ├── test_users.py      # Tests sur /users (6 cas de test)
│   └── test_todos.py      # Tests sur /todos (5 cas de test)
├── reports/               # Rapports HTML générés automatiquement
├── conftest.py            # Fixtures Pytest partagées
├── pytest.ini             # Configuration Pytest
└── requirements.txt       # Dépendances Python
```

---

## ✅ Cas de tests couverts

| Endpoint | Type       | Nombre de tests |
|----------|------------|-----------------|
| /posts   | GET / POST / PUT / DELETE | 14 |
| /users   | GET        | 6               |
| /todos   | GET        | 5               |
| **Total**|            | **25 tests**    |

### Ce qui est testé :
- ✅ Codes de statut HTTP (200, 201, 404)
- ✅ Structure JSON (champs obligatoires)
- ✅ Types de données (string, int, boolean)
- ✅ Temps de réponse (< 2 secondes)
- ✅ Filtres et paramètres de requête
- ✅ Cas nominaux et cas d'erreur

---

## ⚙️ Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/VOTRE_USERNAME/qa-api-framework.git
cd qa-api-framework
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## 🚀 Lancer les tests

### Tous les tests
```bash
pytest
```

### Un fichier spécifique
```bash
pytest tests/test_posts.py
```

### Un test spécifique
```bash
pytest tests/test_posts.py::TestGetPosts::test_get_all_posts_status_200
```

### Avec rapport HTML
```bash
pytest --html=reports/report.html --self-contained-html
```

---

## 📊 Rapport de tests

Après exécution, un rapport HTML est généré dans :
```
reports/report.html
```

Ouvrez-le dans votre navigateur pour voir le résultat détaillé de chaque test.

---

## 🛠️ Technologies utilisées

| Outil          | Usage                              |
|----------------|------------------------------------|
| Python 3.x     | Langage principal                  |
| Pytest         | Framework de tests                 |
| Requests       | Client HTTP                        |
| pytest-html    | Génération de rapports HTML        |

---

## 📡 API testée

Ce framework utilise [JSONPlaceholder](https://jsonplaceholder.typicode.com/) — une API REST publique de démonstration.

---

## 👤 Auteur

**Souhail Benghabrit**  
Ingénieur QA & Test Automation  
[LinkedIn](https://www.linkedin.com/in/souhail-benghabrit) | souhailbenghabrit01@gmail.com
