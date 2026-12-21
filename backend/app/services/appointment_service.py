
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.models.appointment import Appointment
from app.models.time_slot import TimeSlot
from app.schemas.appointment import AppointmentCreate
from datetime import date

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

    try:
        db.add(appointment)
        db.commit()
        db.refresh(appointment)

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

    appointment.status = "cancelled"

    db.commit()
    db.refresh(appointment)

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

    appointment.slot_id = new_slot_id

    try:
        db.commit()
        db.refresh(appointment)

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