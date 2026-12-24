
import pytest

from app.services.doctor_service import doctor_cache


# Clear the global doctor cache before and after every test.
@pytest.fixture(autouse=True)
def clear_doctor_cache():
    doctor_cache.clear()
    yield
    doctor_cache.clear()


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


def create_admin_token(client):
    register_user(
        client,
        "Test Admin",
        "admin@example.com",
        "admin"
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "admin@example.com",
            "password": "Doctor@123"
        }
    )

    return response.json()["access_token"]


def create_doctor(client, token, name, email, specialization, fee):
    return client.post(
        "/doctors/",
        json={
            "name": name,
            "email": email,
            "password": "Doctor@123",
            "specialization": specialization,
            "consultation_fee": str(fee)
        },
        headers={"Authorization": f"Bearer {token}"}
    )


def test_get_all_doctors(client):
    token = create_admin_token(client)

    create_doctor(
        client, token, "Dr. Ravi", "ravi@example.com",
        "General", 500
    )
    create_doctor(
        client, token, "Dr. Divya", "divya@example.com",
        "Dental", 700
    )

    response = client.get("/doctors/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_doctor_by_id(client):
    token = create_admin_token(client)

    create_response = create_doctor(
        client, token, "Dr. Ravi", "ravi@example.com",
        "General", 500
    )

    doctor_id = create_response.json()["id"]

    response = client.get(f"/doctors/{doctor_id}")

    assert response.status_code == 200
    assert response.json()["user"]["name"] == "Dr. Ravi"


def test_get_doctor_by_invalid_id(client):
    response = client.get("/doctors/9999")

    assert response.status_code == 404


def test_filter_doctors_by_specialization(client):
    token = create_admin_token(client)

    create_doctor(
        client, token, "Dr. Ravi", "ravi@example.com",
        "General", 500
    )
    create_doctor(
        client, token, "Dr. Divya", "divya@example.com",
        "Dental", 700
    )

    response = client.get("/doctors/?specialization=General")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["specialization"] == "General"


def test_search_doctors_by_name(client):
    token = create_admin_token(client)

    create_doctor(
        client, token, "Dr. Ravi", "ravi@example.com",
        "General", 500
    )
    create_doctor(
        client, token, "Dr. Divya", "divya@example.com",
        "Dental", 700
    )

    response = client.get("/doctors/?name=Ravi")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["user"]["name"] == "Dr. Ravi"


def test_doctor_pagination(client):
    token = create_admin_token(client)

    create_doctor(
        client, token, "Dr. Ravi", "ravi@example.com",
        "General", 500
    )
    create_doctor(
        client, token, "Dr. Divya", "divya@example.com",
        "Dental", 700
    )
    create_doctor(
        client, token, "Dr. Kiran", "kiran@example.com",
        "ENT", 600
    )

    page_one = client.get("/doctors/?page=1&size=2")
    page_two = client.get("/doctors/?page=2&size=2")

    assert page_one.status_code == 200
    assert page_two.status_code == 200

    assert len(page_one.json()) == 2
    assert len(page_two.json()) == 1

    first_page_ids = {doctor["id"] for doctor in page_one.json()}
    second_page_ids = {doctor["id"] for doctor in page_two.json()}

    assert first_page_ids.isdisjoint(second_page_ids)


def test_sort_doctors_by_fee_ascending(client):
    token = create_admin_token(client)

    create_doctor(
        client, token, "Dr. Ravi", "ravi@example.com",
        "General", 500
    )
    create_doctor(
        client, token, "Dr. Divya", "divya@example.com",
        "Dental", 700
    )
    create_doctor(
        client, token, "Dr. Kiran", "kiran@example.com",
        "ENT", 600
    )

    response = client.get(
        "/doctors/?sort_by=consultation_fee&order=asc"
    )

    assert response.status_code == 200

    fees = [
        float(doctor["consultation_fee"])
        for doctor in response.json()
    ]

    assert fees == sorted(fees)


def test_invalid_sort_option(client):
    response = client.get("/doctors/?sort_by=invalid")

    assert response.status_code == 422
