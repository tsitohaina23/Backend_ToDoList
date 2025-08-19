from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import tasks

Base.metadata.create_all(bind=engine)

tags_metadata = [
    {
        "name":"Tasks",
        "description": "CRUD des tâches (créer, lister, lire, mettre à jour, supprimer , toggle)."
    }
]

app = FastAPI(
    title="ToDoList API (FastAPI+ SQLite)",
    version="1.0.0",
    openapi_tags=tags_metadata
)

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials= True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

@app.get("/health")
def health():
    return {"status": "oK"}

app.include_router(tasks.router)