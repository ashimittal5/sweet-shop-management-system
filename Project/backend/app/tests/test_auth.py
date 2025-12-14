from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal
from app.models.user import User

client = TestClient(app)


def clear_users():
    db = SessionLocal()
    db.query(User).delete()
    db.commit()
    db.close()


def test_user_registration():
    clear_users()

    response = client.post(
        "/api/auth/register",
        json={
            "username": "testuser",
            "password": "testpass123"
        }
    )

    assert response.status_code == 201
    assert response.json()["username"] == "testuser"


def test_duplicate_user_registration():
    clear_users()

    client.post(
        "/api/auth/register",
        json={
            "username": "duplicateuser",
            "password": "pass123"
        }
    )

    response = client.post(
        "/api/auth/register",
        json={
            "username": "duplicateuser",
            "password": "pass123"
        }
    )

    assert response.status_code == 400
def test_user_login_success():
    clear_users()

    client.post(
        "/api/auth/register",
        json={
            "username": "loginuser",
            "password": "loginpass"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "username": "loginuser",
            "password": "loginpass"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_user_login_failure():
    clear_users()

    response = client.post(
        "/api/auth/login",
        json={
            "username": "wrong",
            "password": "wrong"
        }
    )

    assert response.status_code == 401
