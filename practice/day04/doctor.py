"""Module Defining the Doctor class for managing Doctor information"""

class Doctor:
    def __init__(self, doctor_id, name, specialization, available_slots):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.available_slots = available_slots

    def display_details(self):
        print("Doctor ID:", self.doctor_id)
        print("Name:", self.name)
        print("Specialization:", self.specialization)
        print("Available Slots:", self.available_slots)

