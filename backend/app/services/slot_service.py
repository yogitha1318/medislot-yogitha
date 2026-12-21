
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.doctor import Doctor
from app.models.time_slot import TimeSlot
from app.schemas.time_slot import TimeSlotCreate

from app.models.appointment import Appointment
from app.schemas.time_slot import TimeSlotUpdate

def create_slots(
    db: Session,
    doctor_id: int,
    slot_data: TimeSlotCreate
):
    doctor = db.scalar(
        select(Doctor).where(Doctor.id == doctor_id)
    )

    if doctor is None:
        raise LookupError("Doctor not found")

    current_datetime = datetime.combine(
        slot_data.slot_date,
        slot_data.start_time
    )

    end_datetime = datetime.combine(
        slot_data.slot_date,
        slot_data.end_time
    )

    new_slots = []

    while (
        current_datetime + timedelta(
            minutes=slot_data.duration_minutes
        )
    ) <= end_datetime:

        slot_start = current_datetime.time()

        slot_end = (
            current_datetime + timedelta(
                minutes=slot_data.duration_minutes
            )
        ).time()

        new_slots.append(
            TimeSlot(
                doctor_id=doctor_id,
                slot_date=slot_data.slot_date,
                start_time=slot_start,
                end_time=slot_end
            )
        )

        current_datetime += timedelta(
            minutes=slot_data.duration_minutes
        )

    try:
        db.add_all(new_slots)
        db.commit()

        for slot in new_slots:
            db.refresh(slot)

        return new_slots

    except IntegrityError:
        db.rollback()
        raise ValueError(
            "One or more time slots already exist"
        )


def get_doctor_slots(
    db: Session,
    doctor_id: int,
    slot_date
):
    doctor = db.scalar(
        select(Doctor).where(Doctor.id == doctor_id)
    )

    if doctor is None:
        raise LookupError("Doctor not found")

    slots = db.scalars(
        select(TimeSlot)
        .where(
            TimeSlot.doctor_id == doctor_id,
            TimeSlot.slot_date == slot_date
        )
        .order_by(TimeSlot.start_time)
    ).all()

    return slots

def get_slot_by_id(db: Session, slot_id: int):

    slot = db.scalar(
        select(TimeSlot).where(
            TimeSlot.id == slot_id
        )
    )

    if slot is None:
        raise LookupError("Time slot not found")

    return slot

def update_slot(
    db: Session,
    slot_id: int,
    slot_data: TimeSlotUpdate
):
    slot = db.scalar(
        select(TimeSlot).where(
            TimeSlot.id == slot_id
        )
    )

    if slot is None:
        raise LookupError("Time slot not found")

    existing_appointment = db.scalar(
        select(Appointment).where(
            Appointment.slot_id == slot_id,
            # Appointment.status == "booked"
        )
    )

    if existing_appointment is not None:
        raise ValueError(
            "Cannot update a  time slot with appointment history"
        )

    slot.start_time = slot_data.start_time
    slot.end_time = slot_data.end_time

    db.commit()
    db.refresh(slot)

    return slot


def delete_slot(db: Session, slot_id: int):

    slot = db.scalar(
        select(TimeSlot).where(
            TimeSlot.id == slot_id
        )
    )

    if slot is None:
        raise LookupError("Time slot not found")

    existing_appointment = db.scalar(
        select(Appointment).where(
            Appointment.slot_id == slot_id
        )
    )

    if existing_appointment is not None:
        raise ValueError(
            "Cannot delete a time slot with appointment history"
        )

    db.delete(slot)
    db.commit()

    return slot