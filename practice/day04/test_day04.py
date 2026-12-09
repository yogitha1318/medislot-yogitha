import pytest 

from doctor import Doctor
from patient import Patient
from clinic import Clinic
from appointments import Appointment
from exceptions import SlotAlreadyBookedError

def test_patient_details():
    p = Patient(1, "Anu", "9876543210")

    assert p.patient_id == 1
    assert p.name == "Anu"
    assert p.phone == "9876543210"

def test_doctor_details():
    d = Doctor(101, "Dr. Ravi", "Cardiology", ["9:00"])

    assert d.doctor_id == 101
    assert d.name == "Dr. Ravi"
    assert d.specialization == "Cardiology"

def test_add_doctor():
    c = Clinic()
    d = Doctor(101, "Dr. Ravi", "Cardiology", ["9:00"])

    c.add_doctor(d)

    assert d in c.doctors

def test_add_patient():
    c = Clinic()
    p = Patient(1, "Anu", "9876543210")

    c.add_patient(p)

    assert p in c.patients

def test_add_multiple_doctors():
    c = Clinic()

    doctor1 = Doctor(1, "Dr. Ravi", "Cardiology", ["09:00"])
    doctor2 = Doctor(2, "Dr. Priya", "ENT", ["10:00"])

    c.add_doctor(doctor1)
    c.add_doctor(doctor2)

    assert len(c.doctors) == 2

def test_add_multiple_patients():
    c = Clinic()

    patient1 = Patient(1, "Ravi", "9876543210")
    patient2 = Patient(2, "Anu", "9876543211")

    c.add_patient(patient1)
    c.add_patient(patient2)

    assert len(c.patients) == 2

def test_invalid_patient():
    c = Clinic()
    d = Doctor(101, "Dr. Ravi", "Cardiology", ["9:00"])

    c.add_doctor(d)

    c.book(101, 999)

    assert len(c.appointments) == 0

def test_appointment_creation():
    doctor = Doctor(101, "Dr. Ravi", "Cardiology", ["09:00"])
    patient = Patient(201, "Ravi", "9876543210")

    appointment = Appointment(1, patient, doctor, "09:00")

    assert appointment.appointment_id == 1
    assert appointment.patient == patient
    assert appointment.doctor == doctor
    assert appointment.slot == "09:00"
    assert appointment.status == "Booked"

def test_cancel_invalid_appointment():
    c = Clinic()

    c.cancel(100)

    assert len(c.appointments) == 0

def test_reschedule_appointment():
    c = Clinic()

    doctor = Doctor(1, "Dr. Ravi", "Cardiology", ["09:15"])
    patient = Patient(1, "Ravi", "9876543210")

    appointment = Appointment(1, patient, doctor, "09:00")
    c.appointments.append(appointment)

    c.reschedule(1, "09:15")

    assert appointment.slot == "09:15"
    assert "09:00" in doctor.available_slots
    assert "09:15" not in doctor.available_slots

def test_reschedule_to_unavailable_slot():
    c = Clinic()

    doctor = Doctor(1, "Dr. Ravi", "Cardiology", [])
    patient = Patient(1, "Ravi", "9876543210")

    appointment = Appointment(1, patient, doctor, "09:00")
    c.appointments.append(appointment)

    with pytest.raises(SlotAlreadyBookedError):
        c.reschedule(1, "09:15")

    assert appointment.slot == "09:00"
    