"""Run only in CI against a newly provisioned PostgreSQL integration database."""
import os
import secrets

from fastapi.testclient import TestClient

os.environ["JWT_SECRET"] = secrets.token_urlsafe(48)
os.environ["CLIENT_IDS"] = "iris-svm-api,second-project-api"

from app.db import engine
from app.main import app

assert engine.dialect.name == "postgresql"
credentials = {"email": "integration@example.test", "password": secrets.token_urlsafe(20)}
with TestClient(app) as client:
    registration = client.post("/register", json=credentials)
    assert registration.status_code == 201
    subject = registration.json()["id"]
engine.dispose()
with TestClient(app) as client:
    for service in ("iris-svm-api", "second-project-api"):
        login = client.post("/login", json={**credentials, "client_id": service})
        assert login.status_code == 200 and login.json()["user"]["id"] == subject
print("Identity PostgreSQL: one account reused by two clients across connections.")
