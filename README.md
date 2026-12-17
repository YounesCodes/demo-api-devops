## API de démo DevOps

API REST en Python (FastAPI) dans le cadre du test technique.

### Fonctionnalités

- API conteneurisée avec Docker
- Tests avec Pytest
- CI/CD avec Github Actions (to-do)
- Déploiement sur Kubernetes (to-do)
- IaC en Terraform (to-do)

### Endpoints de l'API

| Méthode | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Retourne un message de bienvenue. |
| `GET` | `/health` | Vérifie l'état de fonctionnement de l'API. |
| `GET` | `/info` | Retourne le nom et la version de l'application. |
| `GET` | `/tasks` | Retourne la liste des tâches d'exemple et leur état. | 

### Exécution en local

Commencez par cloner le repo:
```bash
git clone https://github.com/YounesCodes/demo-api-devops

cd demo-api-devops
```

Deux méthodes pour lancer l'API:

#### 1. Serveur local:

```bash
# créer un env virtuel
python -m venv .venv

# activer l'env
source .venv/bin/activate

# installer les dépendances
pip install -r requirements.txt

# démarrer l'API
uvicorn main:app --reload

# L'API sera accessible à l'adresse : http://localhost:8000
```
#### 2. Lancer avec Docker:

```bash
# build l'image
docker build -t demo-api-devops .

# démarrer le conteneur
docker run -p 8000:8000 demo-api-devops
```

### Choix techniques

- **FastAPI :** framework moderne, léger et performant pour développer des APIs.
- **Image Docker Python 3.11-alpine :** Image légère qui convient dans ce contexte.
- **Versions de dépendances pinnées / Versions actions spécifiées par hash :** Pour garantir la stabilité et la sécurité de notre API aux attaques de type supply chain provenant d'actions ou de dépendances compromises/vulnérables.


### Ce que j'améliorerais

- Push de l'image de la pipeline CI dans une registry (Docker ou GHCR)
- Tests plus poussés (lint, typechecking)
- Scan de sécurité (Semgrep, Trivy, audit des dépendances)

