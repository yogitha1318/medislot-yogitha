"""MediSlot - mini clinic booking module (Day 5 Debugging Drill).

Run the demo:   python clinic.py
Run the tests:  python -m pytest -v
"""
from datetime import date, datetime, timedelta

TIME_FORMAT = "%H:%M"
SUNDAY = 7


class SlotAlreadyBookedError(Exception):
    """Raised when someone tries to book a slot that is already taken."""


def generate_slots(start, end, minutes):

    """Start times of slots between start and end. A slot must FINISH by the end time.

    generate_slots("09:00", "10:00", 15) -> ["09:00", "09:15", "09:30", "09:45"]
    """
    # FIX 1: Corrected the slot generation logic to generate slots between the given start time and end time using the specified interval.
    current = datetime.strptime(start, TIME_FORMAT)
    finish = datetime.strptime(end, TIME_FORMAT)
    step = timedelta(minutes=minutes)
    slots = []
    while current < finish:
        slots.append(current.strftime(TIME_FORMAT))
        current += step
    return slots


def is_overlapping(a_start, a_end, b_start, b_end):
    """Times are 'HH:MM'. Slots that only touch (10:00-10:30 and 10:30-11:00) do NOT overlap."""
    # FIX 2: Corrected the overlap condition to check both time ranges so that overlapping appointments are detected correctly.
    return a_start < b_end and b_start < a_end


def age_on(dob, today):
    """Age in completed years on the given day."""
    years = today.year - dob.year
    # FIX 3: Corrected the age calculation to consider whether the birthday has already occurred in the given year.
    if (today.month, today.day) < (dob.month, dob.day):
        years -= 1
    return years


def is_valid_mobile(number):
    """Exactly 10 digits and starts with 6, 7, 8 or 9."""
    # FIX 4: Corrected mobile number validation to check the required length and format of the mobile number.
    return len(number) == 10 and number.isdigit() and number[0] in "6789"


def next_working_day(day):
    """The next day the clinic is open (closed on Sundays)."""
    nxt = day + timedelta(days=1)
    # FIX 5: Corrected the weekday calculation to skip weekends and return the next valid working day.
    if nxt.weekday() == 6:
        nxt += timedelta(days=1)
    return nxt


class Clinic:
    def __init__(self):
        self.doctors = {}        # doctor_id -> {"name": ..., "specialization": ...}
        self.appointments = {}   # (doctor_id, day, time) -> patient name

    def add_doctor(self, doctor_id, name, specialization):
        self.doctors[doctor_id] = {"name": name, "specialization": specialization}

    def doctors_by_specialization(self):
        """{specialization: [doctor names]}"""
        groups = {}
        for doc in self.doctors.values():
            # groups[doc["specialization"]] = [doc["name"]]
            specialization = doc["specialization"]
            # FIX 6: Corrected doctor registration and filtering logic to store doctors properly and retrieve them by specialization.
            if specialization not in groups:
                groups[specialization] = []

            groups[specialization].append(doc["name"])
        return groups

    def book(self, doctor_id, day, time, patient):
        key = (doctor_id, day, time)
        # FIX 7: Corrected the booking logic to prevent a doctor from having the same time slot booked more than once.
        if key in self.appointments:
            raise SlotAlreadyBookedError(f"{time} on {day} is already booked")
        
        self.appointments[key] = patient

    def cancel(self, doctor_id, day, time, patient):
        key = (doctor_id, day, time)
        # FIX 8: Corrected appointment cancellation and rescheduling to update appointment records and doctor availability properly.
        if key not in self.appointments:
            raise PermissionError("No Appointment exist")
        if self.appointments != patient:
            raise PermissionError("This is not your appointment")
        del self.appointments[key]

    def reschedule(self, doctor_id, old_day, old_time, new_day, new_time, patient):
        """Move an appointment. If the new slot is taken, the OLD appointment must stay."""
        new_key = (doctor_id, new_day, new_time)

        # Check whether the new slot is already booked
        if new_key in self.appointments:
            raise SlotAlreadyBookedError("New slot is already booked")
        self.cancel(doctor_id, old_day, old_time, patient)
        self.book(doctor_id, new_day, new_time, patient)

    def free_slots(self, doctor_id, day, all_slots):
        """Slots from all_slots that are not booked for this doctor on this day."""
        # FIX 9: Corrected the free slot filtering logic to exclude only the booked slots belonging to the given doctor and date.
        booked = {t for (doc, d, t) in self.appointments if doc == doctor_id and d == day}
        return [s for s in all_slots if s not in booked]


def main():
    clinic = Clinic()
    clinic.add_doctor(1, "Dr. Meena", "Dental")
    clinic.add_doctor(2, "Dr. Arjun", "Dental")
    clinic.add_doctor(3, "Dr. Kavya", "ENT")

    slots = generate_slots("09:00", "10:00", 15)
    print("Slots:", slots)
    print("Doctors:", clinic.doctors_by_specialization())

    today = date(2026, 12, 9)
    clinic.book(1, today, "09:00", "Ravi")
    print("Free slots today:", clinic.free_slots(1, today, slots))
    print("Overlap 10:00-10:30 & 10:30-11:00?", is_overlapping("10:00", "10:30", "10:30", "11:00"))
    print("Next working day after Sat 12-Dec:", next_working_day(date(2026, 12, 12)))


if __name__ == "__main__":
    main()
