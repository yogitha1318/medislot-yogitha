from exceptions import SlotAlreadyBookedError
from appointments import Appointment


class Clinic:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []
        self.next_appointment_id = 1

    def add_doctor(self, doctor):
        self.doctors.append(doctor)

    def add_patient(self, patient):
        self.patients.append(patient)

    def display_doctors(self):
        for doctor in self.doctors:
            doctor.display_details()

    # def book(self, patient, doctor, slot):
    #     if slot not in doctor.available_slots:
    #         raise SlotAlreadyBookedError("Slot is not available!")

    #     doctor.available_slots.remove(slot)

    #     appointment = Appointment(
    #         self.next_appointment_id, patient, doctor, slot
    #     )

    #     self.appointments.append(appointment)
    #     self.next_appointment_id += 1

    #     print("Appointment booked successfully!")

    def book(self, doctor_id, patient_id):

        selected_doctor = None
        selected_patient = None

        for d in self.doctors:
            if d.doctor_id == doctor_id:
                selected_doctor = d

        for p in self.patients:
            if p.patient_id == patient_id:
                selected_patient = p

        if selected_doctor is None or selected_patient is None:
            print("Invalid ID!")
            return

        print("Available Slots:", selected_doctor.available_slots)

        slot = input("Enter Slot: ")

        if slot not in selected_doctor.available_slots:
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
        self.next_appointment_id += 1

        print("Appointment booked successfully!")

    def cancel(self, appointment_id):
        for appointment in self.appointments:
            if (appointment.appointment_id == appointment_id
                    and appointment.status == "Booked"):

                appointment.status = "Cancelled"
                # Adding the cancelled slot into doctor available slots
                appointment.doctor.available_slots.append(appointment.slot)

                print("Appointment cancelled successfully!")
                return

        print("Appointment not found!")

    def reschedule(self, appointment_id, new_slot):
        for appointment in self.appointments:
            if (appointment.appointment_id == appointment_id
                    and appointment.status == "Booked"):

                doctor = appointment.doctor

                if new_slot not in doctor.available_slots:
                    raise SlotAlreadyBookedError("New slot is not available!")

                doctor.available_slots.remove(new_slot)
                doctor.available_slots.append(appointment.slot)

                appointment.slot = new_slot

                print("Appointment rescheduled successfully!")
                return

        print("Appointment not found!")

    def display_appointments(self):
        if not self.appointments:
            print("No appointments available")
            return

        for appointment in self.appointments:
            appointment.display_details()
            print("--------------------")

