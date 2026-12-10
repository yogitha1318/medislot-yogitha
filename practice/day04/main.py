""" Starting Point for the Medislot - Clinic Appointment System """

import logging
import doctor
import patient
import clinic
from exceptions import SlotAlreadyBookedError

logging.basicConfig(level= logging.INFO, format = "%(asctime)s - %(levelname)s - %(name)s - %(message)s" )


logger= logging.getLogger(__name__)

logger.info("Medislot Application")
# Create clinic
my_clinic = clinic.Clinic()

# Create doctors
doctor1 = doctor.Doctor(
    101, "Dr. Ravi", "Cardiology",
    ["9:00", "9:15", "9:30"]
)

doctor2 = doctor.Doctor(
    102, "Dr. Priya", "Dermatology",
    ["10:00", "10:15", "10:30"]
)

# Create patients
patient1 = patient.Patient(1, "Anu", "9876543210")
patient2 = patient.Patient(2, "Ravi", "9876543211")

# Add to clinic
my_clinic.add_doctor(doctor1)
my_clinic.add_doctor(doctor2)

my_clinic.add_patient(patient1)
my_clinic.add_patient(patient2)


# CLI menu
while True:

    print("\n===== MEDISLOT CLINIC =====")
    print("1. View Doctors")
    print("2. Book Appointment")
    print("3. Cancel Appointment")
    print("4. Reschedule Appointment")
    print("5. View Appointments")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        my_clinic.display_doctors()

    elif choice == "2":

        doctor_id = int(input("Enter Doctor ID: "))
        patient_id = int(input("Enter Patient ID: "))

        try:
            my_clinic.book(doctor_id, patient_id)

        except SlotAlreadyBookedError as e:
            logger.warning("Booking failed: ")
            print(e)

    elif choice == "3":
        appointment_id = int(input("Enter Appointment ID: "))
        my_clinic.cancel(appointment_id)

    elif choice == "4":
        appointment_id = int(input("Enter Appointment ID: "))
        new_slot = input("Enter New Slot: ")

        try:
            my_clinic.reschedule(appointment_id, new_slot)
        except SlotAlreadyBookedError as e:
            print(e)

    elif choice == "5":
        my_clinic.display_appointments()

    elif choice == "6":
        logger.info("MediSlot application stopped")
        print("Thank you for using MediSlot!")
        break

    else:
        logger.warning("Invalid Choice")
        # print("Invalid choice!")
