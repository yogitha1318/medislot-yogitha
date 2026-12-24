
def register_user(client, name, email, role):
    return client.post(
        "/auth/register",
        json={
            "name": name,
            "email": email,
            "password": "Doctor@123",
            "role": role
        }
    )


def login_user(client, email):
    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "Doctor@123"
        }
    )
    return response.json()["access_token"]


def create_admin_token(client):
    register_user(
        client,
        "Test Admin",
        "admin@example.com",
        "admin"
    )
    return login_user(client, "admin@example.com")


def create_doctor_payload():
    return {
        "name": "Dr. Ravi",
        "email": "ravi@example.com",
        "password": "Doctor@123",
        "specialization": "General",
        "consultation_fee": "500"
    }


def test_admin_can_create_doctor(client):
    token = create_admin_token(client)

    response = client.post(
        "/doctors/",
        json=create_doctor_payload(),
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    assert response.json()["specialization"] == "General"
    assert response.json()["consultation_fee"] == "500.00"
    assert response.json()["user"]["name"] == "Dr. Ravi"


def test_patient_cannot_create_doctor(client):
    register_user(
        client,
        "Test Patient",
        "patient@example.com",
        "patient"
    )
    token = login_user(client, "patient@example.com")

    response = client.post(
        "/doctors/",
        json=create_doctor_payload(),
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403


def test_admin_can_update_doctor(client):
    token = create_admin_token(client)

    create_response = client.post(
        "/doctors/",
        json=create_doctor_payload(),
        headers={"Authorization": f"Bearer {token}"}
    )

    doctor_id = create_response.json()["id"]

    response = client.put(
        f"/doctors/{doctor_id}",
        json={
            "specialization": "Dental",
            "consultation_fee": "700"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["specialization"] == "Dental"
    assert response.json()["consultation_fee"] == "700.00"


def test_admin_can_delete_doctor(client):
    token = create_admin_token(client)

    create_response = client.post(
        "/doctors/",
        json=create_doctor_payload(),
        headers={"Authorization": f"Bearer {token}"}
    )

    doctor_id = create_response.json()["id"]

    response = client.delete(
        f"/doctors/{doctor_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Doctor deleted successfully"


def test_patient_cannot_update_or_delete_doctor(client):
    admin_token = create_admin_token(client)

    create_response = client.post(
        "/doctors/",
        json=create_doctor_payload(),
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    doctor_id = create_response.json()["id"]

    register_user(
        client,
        "Test Patient",
        "patient@example.com",
        "patient"
    )
    patient_token = login_user(client, "patient@example.com")

    headers = {"Authorization": f"Bearer {patient_token}"}

    update_response = client.put(
        f"/doctors/{doctor_id}",
        json={"consultation_fee": "800"},
        headers=headers
    )

    delete_response = client.delete(
        f"/doctors/{doctor_id}",
        headers=headers
    )

    assert update_response.status_code == 403
    assert delete_response.status_code == 403
