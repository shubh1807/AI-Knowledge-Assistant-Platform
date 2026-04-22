import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.main import app

TEST_DB_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_register_success(client):
    res = client.post("/auth/register", json={"user_id": "alice", "password": "securepass"})
    assert res.status_code == 201
    assert res.json()["user_id"] == "alice"


def test_register_duplicate(client):
    client.post("/auth/register", json={"user_id": "alice", "password": "securepass"})
    res = client.post("/auth/register", json={"user_id": "alice", "password": "securepass"})
    assert res.status_code == 409


def test_register_password_too_short(client):
    res = client.post("/auth/register", json={"user_id": "bob", "password": "short"})
    assert res.status_code == 422


def test_register_password_too_long(client):
    res = client.post("/auth/register", json={"user_id": "bob", "password": "x" * 73})
    assert res.status_code == 422


def test_login_success(client):
    client.post("/auth/register", json={"user_id": "alice", "password": "securepass"})
    res = client.post("/auth/login", json={"user_id": "alice", "password": "securepass"})
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post("/auth/register", json={"user_id": "alice", "password": "securepass"})
    res = client.post("/auth/login", json={"user_id": "alice", "password": "wrongpass"})
    assert res.status_code == 401


def test_login_unknown_user(client):
    res = client.post("/auth/login", json={"user_id": "ghost", "password": "securepass"})
    assert res.status_code == 401
