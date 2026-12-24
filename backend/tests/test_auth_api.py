def register_patient(client, email="patient@example.com"):
    return client.post(
        "/auth/register",
        json={
            "name": "Test Patient",
            "email": email,
            "password": "Patient@123",
            "role": "patient"
        }
    )


def login_patient(client, email="patient@example.com"):
    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "Patient@123"
        }
    )
    return response.json()["access_token"]


def test_register_patient(client):
    response = register_patient(client)

    assert response.status_code == 201
    assert response.json()["name"] == "Test Patient"
    assert response.json()["email"] == "patient@example.com"
    assert response.json()["role"] == "patient"
    assert "password_hash" not in response.json()


def test_register_duplicate_email(client):
    first_response = register_patient(client)
    second_response = register_patient(client)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_login_success(client):
    register_patient(client)

    response = client.post(
        "/auth/login",
        json={
            "email": "patient@example.com",
            "password": "Patient@123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_invalid_password(client):
    register_patient(client)

    response = client.post(
        "/auth/login",
        json={
            "email": "patient@example.com",
            "password": "WrongPassword@123"
        }
    )

    assert response.status_code == 401


def test_get_me_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code == 401


def test_get_me_with_token(client):
    register_patient(client)
    token = login_patient(client)

    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "patient@example.com"


def test_patient_cannot_access_admin_check(client):
    register_patient(client)
    token = login_patient(client)

    response = client.get(
        "/auth/admin-check",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403