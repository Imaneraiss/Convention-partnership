import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from app.models.user import User
from app.auth import hash_password
import os

# Utilise l'URL de test définie dans docker-compose (db_test) ou une valeur par défaut
TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL", "postgresql://postgres:postgres@db_test:5432/conventions_test")

engine = create_engine(TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db():
    # Crée les tables
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Supprime les tables après chaque test pour isoler les tests
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            db.close()
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

# --- FIXTURES UTILISATEURS ---

@pytest.fixture
def charge_user(db):
    user = User(
        nom="Dupont", prenom="Jean", email="charge@um5.ac.ma",
        mot_de_passe=hash_password("password123"), role="CHARGE", actif=True, premiere_connexion=False
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@pytest.fixture
def sg_user(db):
    user = User(
        nom="Martin", prenom="Sophie", email="sg@um5.ac.ma",
        mot_de_passe=hash_password("password123"), role="SG", actif=True, premiere_connexion=False
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@pytest.fixture
def auth_token_charge(client, charge_user):
    response = client.post(
        "/api/auth/login", 
        json={"email": "charge@um5.ac.ma", "mot_de_passe": "password123"} # <-- CORRIGÉ
    )
    assert response.status_code == 200, f"Erreur login: {response.json()}"
    return response.json()["access_token"]

@pytest.fixture
def auth_token_sg(client, sg_user):
    response = client.post(
        "/api/auth/login", 
        json={"email": "sg@um5.ac.ma", "mot_de_passe": "password123"} # <-- CORRIGÉ
    )
    assert response.status_code == 200, f"Erreur login: {response.json()}"
    return response.json()["access_token"]