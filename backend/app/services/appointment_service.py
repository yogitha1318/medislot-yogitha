
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.models.appointment import Appointment
from app.models.time_slot import TimeSlot
from app.schemas.appointment import AppointmentCreate
from datetime import date

from app.services.slot_service import clear_doctor_slot_cache

def book_appointment(
    db: Session,
    patient_id: int,
    appointment_data: AppointmentCreate
):
    slot = db.scalar(
        select(TimeSlot).where(
            TimeSlot.id == appointment_data.slot_id
        )
    )

    if slot is None:
        raise LookupError("Time slot not found")

    existing_appointment = db.scalar(
        select(Appointment).where(
            Appointment.slot_id == slot.id,
            Appointment.status == "booked"
        )
    )

    if existing_appointment is not None:
        raise ValueError("Time slot is already booked")

    appointment = Appointment(
        slot_id=slot.id,
        patient_id=patient_id,
        status="booked",
        reason=appointment_data.reason
    )

    # Save slot details before committing
    doctor_id = slot.doctor_id
    slot_date = slot.slot_date


    try:
        db.add(appointment)
        db.commit()
        db.refresh(appointment)

        # Clear cached slots after successful booking
        clear_doctor_slot_cache(
            doctor_id,
            slot_date
        )


        return db.scalar(
            select(Appointment)
            .options(joinedload(Appointment.slot))
            .where(Appointment.id == appointment.id)
        )

    except IntegrityError:
        db.rollback()
        raise ValueError("Time slot is already booked")


def get_my_appointments(
    db: Session,
    patient_id: int
):
    return db.scalars(
        select(Appointment)
        .options(joinedload(Appointment.slot))
        .where(Appointment.patient_id == patient_id)
        .order_by(Appointment.created_at.desc())
    ).unique().all()


def cancel_appointment(
    db: Session,
    appointment_id: int,
    patient_id: int
):
    appointment = db.scalar(
        select(Appointment).where(
            Appointment.id == appointment_id,
            Appointment.patient_id == patient_id
        )
    )

    if appointment is None:
        raise LookupError("Appointment not found")

    if appointment.status != "booked":
        raise ValueError("Only booked appointments can be cancelled")

    # Get the slot details before cancellation
    slot = db.scalar(
        select(TimeSlot).where(
            TimeSlot.id == appointment.slot_id
        )
    )
    if slot is None:
        raise LookupError("Time slot not found")

    doctor_id = slot.doctor_id
    slot_date = slot.slot_date

    appointment.status = "cancelled"

    db.commit()
    db.refresh(appointment)
    
    # Clear cached slots after successful cancellation
    clear_doctor_slot_cache(
        doctor_id,
        slot_date
    )

    return appointment


def reschedule_appointment(
    db: Session,
    appointment_id: int,
    patient_id: int,
    new_slot_id: int
):
    appointment = db.scalar(
        select(Appointment).where(
            Appointment.id == appointment_id,
            Appointment.patient_id == patient_id
        )
    )

    if appointment is None:
        raise LookupError("Appointment not found")

    if appointment.status != "booked":
        raise ValueError("Only booked appointments can be rescheduled")

     # Get old slot details
    old_slot = db.scalar(
        select(TimeSlot).where(
            TimeSlot.id == appointment.slot_id
        )
    )

    if old_slot is None:
        raise LookupError("Old time slot not found")


    new_slot = db.scalar(
        select(TimeSlot).where(
            TimeSlot.id == new_slot_id
        )
    )

    if new_slot is None:
        raise LookupError("New time slot not found")

    if new_slot.id == appointment.slot_id:
        raise ValueError("This appointment already uses that slot")

    existing_appointment = db.scalar(
        select(Appointment).where(
            Appointment.slot_id == new_slot_id,
            Appointment.status == "booked"
        )
    )

    if existing_appointment is not None:
        raise ValueError("New time slot is already booked")

    # Save old and new slot details
    old_doctor_id = old_slot.doctor_id
    old_slot_date = old_slot.slot_date

    new_doctor_id = new_slot.doctor_id
    new_slot_date = new_slot.slot_date

    appointment.slot_id = new_slot_id

    try:
        db.commit()
        db.refresh(appointment)

         # Clear old slot cache
        clear_doctor_slot_cache(
            old_doctor_id,
            old_slot_date
        )

        # Clear new slot cache
        clear_doctor_slot_cache(
            new_doctor_id,
            new_slot_date
        )

        return db.scalar(
            select(Appointment)
            .options(joinedload(Appointment.slot))
            .where(Appointment.id == appointment.id)
        )

    except IntegrityError:
        db.rollback()
        raise ValueError("New time slot is already booked")

def get_filtered_appointments(
    db: Session,
    status: str | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    page: int = 1,
    size: int = 10
):
    query = (
        select(Appointment)
        .options(joinedload(Appointment.slot))
        .join(Appointment.slot)
    )

    if status:
        query = query.where(
            Appointment.status == status
        )

    if start_date:
        query = query.where(
            TimeSlot.slot_date >= start_date
        )

    if end_date:
        query = query.where(
            TimeSlot.slot_date <= end_date
        )

    offset = (page - 1) * size

    query = (
        query
        .order_by(TimeSlot.slot_date.desc())
        .offset(offset)
        .limit(size)
    )

    return db.scalars(query).unique().all()