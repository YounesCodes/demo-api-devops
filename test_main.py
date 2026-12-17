from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
  response = client.get("/health")
  assert response.status_code == 200
  assert response.json() == {"status": "healthy"}

def test_info():
  response = client.get("/info")
  assert response.status_code == 200
  assert response.json() == {"application":"demo-api-devops","version":"1.0"}

def test_root():
  response = client.get("/")
  assert response.status_code == 200
  assert response.json() == {"message": "Bienvenue sur l'API Demo DevOps"}

def test_tasks():
  response = client.get("/tasks")
  assert response.status_code == 200

  data = response.json()
  assert "tasks" in data

  for task in data["tasks"]:
    assert "id" in task
    assert "name" in task
    assert "status" in task
    assert task["status"] in ("done", "wip")