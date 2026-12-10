import logging

from exceptions import SlotAlreadyBookedError
from appointments import Appointment

"""Module defining the Clinic class for doctors, patients and appointments."""

logger = logging.getLogger(__name__)

class Clinic:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []
        self.next_appointment_id = 1

    def add_doctor(self, doctor):
        self.doctors.append(doctor)
        logger.info("Doctor added: %s", doctor.name)

    def add_patient(self, patient):
        self.patients.append(patient)
        logger.info("Patient added: %s",patient.name)

    def display_doctors(self):
        for doctor in self.doctors:
            doctor.display_details()


    """Books Appointments for Patients with the doctors"""
    def book(self, doctor_id, patient_id):
        selected_doctor = None
        selected_patient = None

        # Checking whether doctor is valid
        for d in self.doctors:
            if d.doctor_id == doctor_id:
                selected_doctor = d

        # Checking whether Patient is valid
        for p in self.patients:
            if p.patient_id == patient_id:
                selected_patient = p

        if selected_doctor is None or selected_patient is None:
            logger.warning("Invalid doctor ID or patient ID")
            # print("Invalid ID!")
            return

        logger.info("Available Slots: %s ", selected_doctor.available_slots)
        # print("Available Slots:", selected_doctor.available_slots)

        slot = input("Enter Slot: ")

        if slot not in selected_doctor.available_slots:
            logger.warning("Requested slot is unavailable: %s", slot)
            raise SlotAlreadyBookedError("Slot is not available!")

        selected_doctor.available_slots.remove(slot)

        # Creating appointments with valid args
        appointment = Appointment(
            self.next_appointment_id,
            selected_patient,
            selected_doctor,
            slot
        )

        self.appointments.append(appointment)

        logger.info(" Appointment booked successfully with id : %s", self.next_appointment_id)

        self.next_appointment_id += 1

        print("Appointment booked successfully!")

    """Cancels Existing appointment """
    def cancel(self, appointment_id):
        for appointment in self.appointments:
            if (appointment.appointment_id == appointment_id
                    and appointment.status == "Booked"):

                appointment.status = "Cancelled"


                # Adding the cancelled slot into doctor available slots
                appointment.doctor.available_slots.append(appointment.slot)

                logging.info("Appointment with Id: %s cancelled Successfully",appointment_id)
                # print("Appointment cancelled successfully!")

                return

        logger.warning("Appointment %s not found or already cancelled", appointment_id)

        print("Appointment not found!")

    """Reschedules the Existing Appointment with new slot"""
    def reschedule(self, appointment_id, new_slot):
        for appointment in self.appointments:
            if (appointment.appointment_id == appointment_id
                    and appointment.status == "Booked"):

                doctor = appointment.doctor

                if new_slot not in doctor.available_slots:
                    logger.warning("New Slot is not available : %s", new_slot)
                    raise SlotAlreadyBookedError("New slot is not available!")

                doctor.available_slots.remove(new_slot)
                doctor.available_slots.append(appointment.slot)

                appointment.slot = new_slot

                print("Appointment rescheduled successfully!")
                return
            
        logger.warning("Appointment %s not found or already rescheduled", appointment_id)
        # print("Appointment not found!")
    
    """ To view all the scheduled appointments """
    def display_appointments(self):
        if not self.appointments:
            print("No appointments available")
            return

        for appointment in self.appointments:
            appointment.display_details()
            print("--------------------")

