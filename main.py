from fastapi import FastAPI

app = FastAPI()

@app.get("/info")
def info():
    return {"application":"demo-api-devops","version":"1.0"}

@app.get("/")
def welcome():
    return {"message": "Bienvenue sur l'API Demo DevOps"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.get("/tasks")
def todo():
    return {
      "tasks": [
        {"id": 1, "name": "build docker image", "status":"done"},
        {"id": 2, "name": "build and test github actions pipeline", "status":"done"},
        {"id": 3, "name": "deploy to k8s", "status":"done"},
        {"id": 4, "name": "cluster creation with Terraform", "status":"done"}
      ]
    }




