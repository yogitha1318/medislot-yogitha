
import doctor
import patient
import clinic
from appointments import SlotAlreadyBookedError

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

    # elif choice == "2":
    #     doctor_id = int(input("Enter Doctor ID: "))
    #     patient_id = int(input("Enter Patient ID: "))

    #     selected_doctor = None
    #     selected_patient = None

    #     for d in my_clinic.doctors:
    #         if d.doctor_id == doctor_id:
    #             selected_doctor = d

    #     for p in my_clinic.patients:
    #         if p.patient_id == patient_id:
    #             selected_patient = p

    #     if selected_doctor is None or selected_patient is None:
    #         print("Invalid ID!")
    #         continue

    #     print("Available Slots:", selected_doctor.available_slots)
    #     slot = input("Enter Slot: ")

    #     try:
    #         my_clinic.book(selected_patient, selected_doctor, slot)
    #     except SlotAlreadyBookedError as e:
    #         print(e)
    elif choice == "2":

        doctor_id = int(input("Enter Doctor ID: "))
        patient_id = int(input("Enter Patient ID: "))

        try:
            my_clinic.book(doctor_id, patient_id)

        except SlotAlreadyBookedError as e:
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
        print("Thank you for using MediSlot!")
        break

    else:
        print("Invalid choice!")
