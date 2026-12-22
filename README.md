## medislot-yogitha

## Tools Versions:
- Python 3.15.2
- node v26.13.1
- npm 11.20.0
- psql (PostgreSQL) 19.0
- git version 2.56.1.windows.1
- pip 26.2.2
## Project name : MediSlot — Clinic Appointment Booking
## Name: Yogitha Pashikanti
## About Project: 
MediSlot is a Clinic Appointment Booking System, where users / patients will be booking slots for an appointment with Doctors, and Doctors will view their own Schedule, Admin will maintain the records of both patients and doctors. This mainly avoids the use of paper writings and double bookings.


### Why is the slot cache TTL short?

I used a short TTL of **30 seconds** for the slot cache because doctor availability can change frequently when patients book, cancel, or reschedule appointments.

If the cache stays for a long time, users might see outdated slot information. A short TTL helps keep the slot information fresh.


