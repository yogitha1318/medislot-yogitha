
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
    assert response.status_code == 200
    return response.json()["access_token"]


def create_admin_token(client):
    register_user(
        client, "Test Admin", "admin@example.com", "admin"
    )
    return login_user(client, "admin@example.com")


def create_patient_token(client, name, email):
    register_user(client, name, email, "patient")
    return login_user(client, email)


def create_doctor_and_slots(client, admin_token):
    doctor_response = client.post(
        "/doctors/",
        json={
            "name": "Dr. Ravi",
            "email": "ravi@example.com",
            "password": "Doctor@123",
            "specialization": "General",
            "consultation_fee": "500"
        },
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert doctor_response.status_code == 201
    doctor_id = doctor_response.json()["id"]

    slots_response = client.post(
        f"/doctors/{doctor_id}/slots",
        json={
            "slot_date": "2030-01-15",
            "start_time": "09:00:00",
            "end_time": "11:00:00",
            "duration_minutes": 30
        },
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert slots_response.status_code == 201
    slots = slots_response.json()

    return slots


def book_slot(client, patient_token, slot_id):
    return client.post(
        "/appointments/",
        json={
            "slot_id": slot_id,
            "reason": "General consultation"
        },
        headers={"Authorization": f"Bearer {patient_token}"}
    )


def test_patient_can_book_appointment(client):
    admin_token = create_admin_token(client)

    slots = create_doctor_and_slots(client, admin_token)

    patient_token = create_patient_token(
        client, "Test Patient", "patient@example.com"
    )

    response = book_slot(
        client, patient_token, slots[0]["id"]
    )

    assert response.status_code == 201
    assert response.json()["status"] == "booked"
    assert response.json()["slot_id"] == slots[0]["id"]


def test_patient_cannot_book_already_booked_slot(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_one = create_patient_token(
        client, "Patient One", "patient1@example.com"
    )
    patient_two = create_patient_token(
        client, "Patient Two", "patient2@example.com"
    )

    first_response = book_slot(
        client, patient_one, slots[0]["id"]
    )

    second_response = book_slot(
        client, patient_two, slots[0]["id"]
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_patient_can_view_own_appointments(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_token = create_patient_token(
        client, "Test Patient", "patient@example.com"
    )

    book_slot(client, patient_token, slots[0]["id"])

    response = client.get(
        "/appointments/me",
        headers={"Authorization": f"Bearer {patient_token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["slot_id"] == slots[0]["id"]


def test_patient_can_cancel_appointment(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_token = create_patient_token(
        client, "Test Patient", "patient@example.com"
    )

    booking_response = book_slot(
        client, patient_token, slots[0]["id"]
    )
    appointment_id = booking_response.json()["id"]

    response = client.patch(
        f"/appointments/{appointment_id}/cancel",
        headers={"Authorization": f"Bearer {patient_token}"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"


def test_patient_can_reschedule_appointment(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_token = create_patient_token(
        client, "Test Patient", "patient@example.com"
    )

    booking_response = book_slot(
        client, patient_token, slots[0]["id"]
    )
    appointment_id = booking_response.json()["id"]

    response = client.patch(
        f"/appointments/{appointment_id}/reschedule",
        json={"slot_id": slots[1]["id"]},
        headers={"Authorization": f"Bearer {patient_token}"}
    )

    assert response.status_code == 200
    assert response.json()["slot_id"] == slots[1]["id"]
    assert response.json()["status"] == "booked"


def test_patient_cannot_cancel_another_patients_appointment(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_one = create_patient_token(
        client, "Patient One", "patient1@example.com"
    )
    patient_two = create_patient_token(
        client, "Patient Two", "patient2@example.com"
    )

    booking_response = book_slot(
        client, patient_one, slots[0]["id"]
    )
    appointment_id = booking_response.json()["id"]

    response = client.patch(
        f"/appointments/{appointment_id}/cancel",
        headers={"Authorization": f"Bearer {patient_two}"}
    )

    assert response.status_code == 404


def test_patient_cannot_reschedule_another_patients_appointment(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_one = create_patient_token(
        client, "Patient One", "patient1@example.com"
    )
    patient_two = create_patient_token(
        client, "Patient Two", "patient2@example.com"
    )

    booking_response = book_slot(
        client, patient_one, slots[0]["id"]
    )
    appointment_id = booking_response.json()["id"]

    response = client.patch(
        f"/appointments/{appointment_id}/reschedule",
        json={"slot_id": slots[1]["id"]},
        headers={"Authorization": f"Bearer {patient_two}"}
    )

    assert response.status_code == 404


def test_patient_cannot_reschedule_to_booked_slot(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_one = create_patient_token(
        client, "Patient One", "patient1@example.com"
    )
    patient_two = create_patient_token(
        client, "Patient Two", "patient2@example.com"
    )

    booking_response = book_slot(
        client, patient_one, slots[0]["id"]
    )
    appointment_id = booking_response.json()["id"]

    book_slot(client, patient_two, slots[1]["id"])

    response = client.patch(
        f"/appointments/{appointment_id}/reschedule",
        json={"slot_id": slots[1]["id"]},
        headers={"Authorization": f"Bearer {patient_one}"}
    )

    assert response.status_code == 409


def test_admin_can_view_filtered_appointments(client):
    admin_token = create_admin_token(client)
    slots = create_doctor_and_slots(client, admin_token)

    patient_token = create_patient_token(
        client, "Test Patient", "patient@example.com"
    )

    book_slot(client, patient_token, slots[0]["id"])

    response = client.get(
        "/appointments/?status=booked",
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "booked"


def test_patient_cannot_access_admin_appointment_list(client):
    patient_token = create_patient_token(
        client, "Test Patient", "patient@example.com"
    )

    response = client.get(
        "/appointments/",
        headers={"Authorization": f"Bearer {patient_token}"}
    )

    assert response.status_code == 403


def test_invalid_appointment_date_range(client):
    admin_token = create_admin_token(client)

    response = client.get(
        "/appointments/?start_date=2030-01-20&end_date=2030-01-10",
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert response.status_code == 400


def test_booking_nonexistent_slot_returns_404(client):
    patient_token = create_patient_token(
        client, "Test Patient", "patient@example.com"
    )

    response = book_slot(client, patient_token, 9999)

    assert response.status_code == 404
