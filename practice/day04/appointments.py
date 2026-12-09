
"""Appointment class Represents Medical Appointment between patient and Doctor"""

class Appointment:
    def __init__(self, appointment_id, patient, doctor, slot):
        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.slot = slot
        self.status = "Booked"

    def display_details(self):
        print("Appointment ID:", self.appointment_id)
        print("Patient:", self.patient.name)
        print("Doctor:", self.doctor.name)
        print("Slot:", self.slot)
        print("Status:", self.status)

