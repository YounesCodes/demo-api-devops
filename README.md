## API de démo DevOps

API REST en Python (FastAPI) dans le cadre du test technique.

### Fonctionnalités

- API conteneurisée avec Docker
- Tests avec Pytest
- CI avec Github Actions
- Déploiement sur Kubernetes
- Création du cluster Kubernetes kind avec Terraform

### Endpoints de l'API

| Méthode | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Retourne un message de bienvenue |
| `GET` | `/health` | Vérifie l'état de fonctionnement de l'API |
| `GET` | `/info` | Retourne le nom et la version de l'application |
| `GET` | `/tasks` | Retourne la liste des tâches d'exemple et leur état | 

### Exécution en local

Commencez par cloner le repo:
```bash
git clone https://github.com/YounesCodes/demo-api-devops

cd demo-api-devops
```

Trois méthodes pour lancer l'API:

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
```
#### 2. Lancer avec Docker:

```bash
# build l'image
docker build -t demo-api-devops .

# démarrer le conteneur
docker run -p 8000:8000 demo-api-devops
```

#### 3. Déployer sur Kubernetes avec kind:

```bash
# créer le cluster
kind create cluster --name demo
# ou avec Terraform :
# cd terraform && terraform init && terraform apply && cd ..

# build l'image et la charger dans le cluster
docker build -t demo-api-devops:1.0 .
kind load docker-image demo-api-devops:1.0 --name demo

# déployer
kubectl apply -f k8s/

# accéder à l'API
kubectl port-forward svc/api-service 8000:80
```

L'API sera accessible à l'adresse : http://localhost:8000

### Pipeline CI

À chaque push ou pull request sur `main`, deux jobs s'exécutent :
1. **test** : installe les dépendances et lance les tests.
2. **build_and_test_deploy** : build l'image, la déploie sur un cluster kind éphémère et vérifie que les pods sont prêts et que `/health` répond.

### Choix techniques

- **FastAPI :** framework moderne, léger et performant pour développer des APIs.
- **Image Docker Python 3.11-alpine :** Image légère qui convient dans ce contexte.
- **Versions de dépendances pinnées / Versions actions spécifiées par hash :** Pour garantir la stabilité et la sécurité de notre API aux attaques de type supply chain provenant d'actions ou de dépendances compromises/vulnérables.
- **kind :** léger et tourne sur Docker.
- **Terraform limité à la création du cluster :** Terraform n'apporte pas grand-chose ici par rapport à la simple commande `kind create cluster`. Il sera vraiment utile avec une infra plus complexe (réseau, cluster managé, registry, IAM).


### Ce que j'améliorerais/j'ajouterais

- Push de l'image de la pipeline CI dans une registry (Docker ou GHCR)
- Tests plus poussés (lint, typechecking)
- Scan de sécurité (Semgrep, Trivy, audit des dépendances)
- Surveiller les logs et les métriques de l'API avec Prometheus et Grafana

