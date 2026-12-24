
import pytest

from app.services.slot_service import slot_cache


# Keep the slot cache clean between tests.
@pytest.fixture(autouse=True)
def clear_slot_cache():
    slot_cache.clear()
    yield
    slot_cache.clear()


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
        client, "Test Admin", "admin@example.com", "admin"
    )
    return login_user(client, "admin@example.com")


def create_patient_token(client):
    register_user(
        client, "Test Patient", "patient@example.com", "patient"
    )
    return login_user(client, "patient@example.com")


def create_doctor(client, token):
    response = client.post(
        "/doctors/",
        json={
            "name": "Dr. Ravi",
            "email": "ravi@example.com",
            "password": "Doctor@123",
            "specialization": "General",
            "consultation_fee": "500"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_slot(client, token, doctor_id):
    return client.post(
        f"/doctors/{doctor_id}/slots",
        json={
            "slot_date": "2030-01-15",
            "start_time": "09:00:00",
            "end_time": "11:00:00",
            "duration_minutes": 30
        },
        headers={"Authorization": f"Bearer {token}"}
    )


def test_admin_can_create_slots(client):
    token = create_admin_token(client)
    doctor_id = create_doctor(client, token)

    response = create_slot(client, token, doctor_id)

    assert response.status_code == 201
    assert len(response.json()) == 4
    assert response.json()[0]["doctor_id"] == doctor_id


def test_patient_cannot_create_slots(client):
    admin_token = create_admin_token(client)
    doctor_id = create_doctor(client, admin_token)

    patient_token = create_patient_token(client)

    response = create_slot(client, patient_token, doctor_id)

    assert response.status_code == 403


def test_get_doctor_slots(client):
    token = create_admin_token(client)
    doctor_id = create_doctor(client, token)

    create_slot(client, token, doctor_id)

    response = client.get(
        f"/doctors/{doctor_id}/slots?slot_date=2030-01-15"
    )

    assert response.status_code == 200
    assert len(response.json()) == 4


def test_get_slots_for_invalid_doctor(client):
    response = client.get(
        "/doctors/9999/slots?slot_date=2030-01-15"
    )

    assert response.status_code == 404


def test_admin_can_update_slot(client):
    token = create_admin_token(client)
    doctor_id = create_doctor(client, token)

    create_response = create_slot(client, token, doctor_id)
    slot_id = create_response.json()[0]["id"]

    response = client.put(
        f"/doctors/slots/{slot_id}",
        json={
            "start_time": "09:15:00",
            "end_time": "09:45:00"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["start_time"] == "09:15:00"


def test_admin_can_delete_slot(client):
    token = create_admin_token(client)
    doctor_id = create_doctor(client, token)

    create_response = create_slot(client, token, doctor_id)
    slot_id = create_response.json()[0]["id"]

    response = client.delete(
        f"/doctors/slots/{slot_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Time slot deleted successfully"


def test_patient_cannot_update_or_delete_slot(client):
    admin_token = create_admin_token(client)
    doctor_id = create_doctor(client, admin_token)

    create_response = create_slot(client, admin_token, doctor_id)
    slot_id = create_response.json()[0]["id"]

    patient_token = create_patient_token(client)
    headers = {"Authorization": f"Bearer {patient_token}"}

    update_response = client.put(
        f"/doctors/slots/{slot_id}",
        json={
            "start_time": "09:15:00",
            "end_time": "09:45:00"
        },
        headers=headers
    )

    delete_response = client.delete(
        f"/doctors/slots/{slot_id}",
        headers=headers
    )

    assert update_response.status_code == 403
    assert delete_response.status_code == 403


def test_invalid_slot_time_range(client):
    token = create_admin_token(client)
    doctor_id = create_doctor(client, token)

    response = client.post(
        f"/doctors/{doctor_id}/slots",
        json={
            "slot_date": "2030-01-15",
            "start_time": "11:00:00",
            "end_time": "09:00:00",
            "duration_minutes": 30
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422
