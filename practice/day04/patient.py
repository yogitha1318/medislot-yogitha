"""Module defining Patient Class for managing Patient information"""
class Patient:
    def __init__(self, patient_id, name, phone):
        self.patient_id = patient_id
        self.name = name
        self.phone = phone

    def display_details(self):
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Phone:", self.phone)

